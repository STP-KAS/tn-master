'use strict';

/**
 * Four short TN14 records from four isolated workers.
 *
 * Required environment (never printed):
 *   TN14_WRPC_URL, KASPA_SDK, FUNDER_SECRET_FILE, SECRETS_DIR, OFFCHAIN_DIR
 * Optional:
 *   OUT_PATH  sanitized JSON result
 *
 * Public output contains no addresses, endpoints, transaction ids, or keys.
 */

const fs = require('fs');
const path = require('path');
const { buildPayload, matches } = require('./payload.cjs');

const SOMPI_PER_TKAS = 100_000_000n;
const FUND_SOMPI = 2n * SOMPI_PER_TKAS;
const PAY_SOMPI = 10_000_000n;
const MIN_READY = 150_000_000n;
const DISK_FLOOR_BYTES = 15n * 1000_000_000n;

function must(name) {
  const value = process.env[name];
  if (!value) throw new Error('missing ' + name);
  return value;
}

function publicError(err) {
  let text = err && err.message ? String(err.message) : String(err);
  text = text.replace(/\b\d{1,3}(?:\.\d{1,3}){3}\b/g, '[redacted]');
  text = text.replace(/:\d{2,5}\b/g, '');
  const prefix = 'kaspa' + 'test:';
  text = text.replace(new RegExp(prefix + '[a-z0-9]+', 'gi'), '[address]');
  text = text.replace(/kaspa:[a-z0-9]+/gi, '[address]');
  text = text.replace(/\b[0-9a-f]{64}\b/gi, '[id]');
  text = text.replace(/[A-Za-z]:\\[^\s'"]+/g, '[path]');
  return text.slice(0, 400);
}

function plain(entry) {
  return {
    outpoint: {
      transactionId: String(entry.outpoint.transactionId),
      index: Number(entry.outpoint.index),
    },
    amount: BigInt(entry.amount),
    scriptPublicKey: {
      version: Number(entry.scriptPublicKey.version ?? 0),
      script: String(entry.scriptPublicKey.script),
    },
    blockDaaScore: BigInt(entry.blockDaaScore ?? 0),
    isCoinbase: Boolean(entry.isCoinbase),
  };
}

function spendable(entries, virtualDaa, maturity) {
  return entries.filter((entry) => {
    if (!entry.isCoinbase) return true;
    return virtualDaa - entry.blockDaaScore >= maturity;
  });
}

function selectCovering(entries, needed) {
  const sorted = [...entries].sort((a, b) => (a.amount < b.amount ? -1 : a.amount > b.amount ? 1 : 0));
  const headroom = needed + 50_000_000n;
  const single = sorted.find((entry) => entry.amount >= headroom);
  if (single) return [single];
  const picked = [];
  let sum = 0n;
  for (const entry of sorted) {
    picked.push(entry);
    sum += entry.amount;
    if (sum >= headroom || picked.length >= 8) break;
  }
  if (sum < needed) throw new Error('not enough mature funds to seed workers');
  return picked;
}

async function utxosOf(rpc, address) {
  const response = await rpc.getUtxosByAddresses({ addresses: [address] });
  return (response.entries || []).map(plain);
}

function derive(kaspa, phrase, index) {
  const gen = new kaspa.PrivateKeyGenerator(
    new kaspa.XPrv(new kaspa.Mnemonic(phrase).toSeed('')),
    false,
    0n,
  );
  const key = gen.receiveKey(index);
  return { key, address: key.toAddress('testnet-14').toString() };
}

function loadOrCreateWorkers(kaspa, secretsDir) {
  const file = path.join(secretsDir, 'workers.json');
  let phrases;
  if (fs.existsSync(file)) {
    phrases = JSON.parse(fs.readFileSync(file, 'utf8'));
  } else {
    phrases = {};
    for (const label of ['commit', 'name', 'hunt', 'app']) {
      phrases[label] = kaspa.Mnemonic.random(24).phrase;
    }
    fs.mkdirSync(secretsDir, { recursive: true });
    fs.writeFileSync(file, JSON.stringify(phrases, null, 2), { encoding: 'utf8' });
  }
  const workers = {};
  for (const label of ['commit', 'name', 'hunt', 'app']) {
    workers[label] = {
      primary: derive(kaspa, phrases[label], 0),
      change: derive(kaspa, phrases[label], 1),
    };
  }
  return workers;
}

function assertNoOverlap(addresses) {
  const seen = new Set();
  for (const address of addresses) {
    if (seen.has(address)) throw new Error('worker address overlap');
    seen.add(address);
  }
}

async function maturityOf(kaspa) {
  try {
    const params = kaspa.getNetworkParams('testnet-14');
    const raw = JSON.parse(JSON.stringify(params, (_k, v) => (typeof v === 'bigint' ? v.toString() : v)));
    const bps = Number(raw.bps ?? raw.blocksPerSecond ?? 10);
    if (!Number.isFinite(bps) || bps <= 0) return 1000n;
    return BigInt(bps) * 100n;
  } catch (_err) {
    return 1000n;
  }
}

async function send(kaspa, rpc, spec) {
  const settings = {
    entries: spec.entries,
    changeAddress: spec.from,
    outputs: [{ address: spec.to, amount: spec.amount }],
    priorityFee: 0n,
    networkId: 'testnet-14',
  };
  if (spec.payload) settings.payload = spec.payload;
  if (spec.feeRate != null && Number.isFinite(spec.feeRate) && spec.feeRate > 0) {
    settings.feeRate = spec.feeRate;
  }
  const generator = new kaspa.Generator(settings);
  const pending = await generator.next();
  if (!pending) throw new Error('generator produced no transaction');
  const extra = await generator.next();
  if (extra) throw new Error('generator produced a second transaction');
  pending.sign([spec.key]);
  const txid = String(await pending.submit(rpc));
  return {
    txid,
    feeSompi: pending.feeAmount != null ? pending.feeAmount.toString() : null,
    mass: pending.mass != null ? pending.mass.toString() : null,
  };
}

async function classify(rpc, startHash, ourIds) {
  const chain = await rpc.getVirtualChainFromBlock({
    startHash,
    includeAcceptedTransactionIds: true,
  });
  const removed = (chain.removedChainBlockHashes || []).length;
  const blockHashes = chain.addedChainBlockHashes || [];
  const accepting = new Map();
  let acceptedTotal = 0;
  for (const row of chain.acceptedTransactionIds || []) {
    const block = String(row.acceptingBlockHash || '');
    for (const id of row.acceptedTransactionIds || []) {
      acceptedTotal += 1;
      accepting.set(String(id).toLowerCase(), block);
    }
  }
  const coinbase = new Set();
  const cap = Math.min(blockHashes.length, 1500);
  for (let i = 0; i < cap; i += 1) {
    const block = await rpc.getBlock({ hash: blockHashes[i], includeTransactions: true });
    for (const tx of (block.block && block.block.transactions) || []) {
      const inputs = tx.inputs || [];
      const id = tx.verboseData && tx.verboseData.transactionId
        ? String(tx.verboseData.transactionId).toLowerCase()
        : '';
      if (inputs.length === 0 && id) coinbase.add(id);
    }
  }
  const ours = [];
  for (const id of ourIds) {
    if (accepting.has(id)) ours.push({ id, accepting: accepting.get(id) });
  }
  let external = 0;
  for (const id of accepting.keys()) {
    if (coinbase.has(id) || ourIds.has(id)) continue;
    external += 1;
  }
  return {
    removed,
    addedBlocks: blockHashes.length,
    blocksRead: cap,
    acceptedTotal,
    coinbase: coinbase.size,
    external,
    ours,
  };
}

async function headerOf(rpc, hash) {
  const block = await rpc.getBlock({ hash, includeTransactions: false });
  const header = block.block.header;
  return { daa: BigInt(header.daaScore), timestamp: BigInt(header.timestamp) };
}

async function diskFreeBytes() {
  if (!fs.promises.statfs) return null;
  const stats = await fs.promises.statfs(process.cwd());
  return BigInt(stats.bavail) * BigInt(stats.bsize);
}

async function main() {
  const url = must('TN14_WRPC_URL');
  const kaspa = require(must('KASPA_SDK'));
  const funderFile = must('FUNDER_SECRET_FILE');
  const secretsDir = must('SECRETS_DIR');
  const offchainDir = must('OFFCHAIN_DIR');
  const outPath = process.env.OUT_PATH || path.join(secretsDir, 'result.public.json');

  const free = await diskFreeBytes();
  if (free != null && free < DISK_FLOOR_BYTES) {
    throw new Error('disk headroom is under the 15 GB floor');
  }

  const rpc = new kaspa.RpcClient({
    url,
    encoding: kaspa.Encoding.Borsh,
    networkId: 'testnet-14',
  });
  await rpc.connect();
  try {
    const info = await rpc.getServerInfo();
    if (String(info.networkId) !== 'testnet-14') throw new Error('refusing non-TN14 network');
    if (!info.isSynced) throw new Error('node is not synced');
    const before = await rpc.getInfo();
    const dag = await rpc.getBlockDagInfo();
    const virtualDaa = BigInt(dag.virtualDaaScore);
    const maturity = await maturityOf(kaspa);

    const phrase = fs.readFileSync(funderFile, 'utf8').trim();
    const funder = derive(kaspa, phrase, 0);
    const workers = loadOrCreateWorkers(kaspa, secretsDir);
    assertNoOverlap([
      funder.address,
      ...Object.values(workers).flatMap((worker) => [worker.primary.address, worker.change.address]),
    ]);

    const feeEstimate = await rpc.getFeeEstimate({});
    const estimate = feeEstimate.estimate || feeEstimate;
    const low = estimate.lowBuckets && estimate.lowBuckets[0];
    const normal = estimate.normalBuckets && estimate.normalBuckets[0];
    const priority = estimate.priorityBucket;
    const buckets = {
      low: low ? Number(low.feerate) : null,
      normal: normal ? Number(normal.feerate) : null,
      priority: priority ? Number(priority.feerate) : null,
    };
    const bucketSeconds = {
      low: low ? Number(low.estimatedSeconds) : null,
      normal: normal ? Number(normal.estimatedSeconds) : null,
      priority: priority ? Number(priority.estimatedSeconds) : null,
    };

    const shortLabels = [];
    for (const label of ['commit', 'name', 'hunt', 'app']) {
      const have = spendable(await utxosOf(rpc, workers[label].primary.address), virtualDaa, maturity);
      const sum = have.reduce((acc, entry) => acc + entry.amount, 0n);
      if (sum < MIN_READY) shortLabels.push(label);
    }
    if (shortLabels.length > 0) {
      const funderEntries = spendable(await utxosOf(rpc, funder.address), virtualDaa, maturity);
      const needed = FUND_SOMPI * BigInt(shortLabels.length);
      const settings = {
        entries: selectCovering(funderEntries, needed),
        changeAddress: funder.address,
        outputs: shortLabels.map((label) => ({
          address: workers[label].primary.address,
          amount: FUND_SOMPI,
        })),
        priorityFee: 0n,
        networkId: 'testnet-14',
      };
      if (buckets.normal && buckets.normal > 0) settings.feeRate = buckets.normal;
      const generator = new kaspa.Generator(settings);
      const pending = await generator.next();
      if (!pending) throw new Error('funding generator produced no transaction');
      const extra = await generator.next();
      if (extra) throw new Error('funding generator produced a second transaction');
      pending.sign([funder.key]);
      await pending.submit(rpc);
    }

    const readyDeadline = Date.now() + 90_000;
    for (const label of ['commit', 'name', 'hunt', 'app']) {
      let ready = false;
      while (Date.now() < readyDeadline) {
        const dagNow = await rpc.getBlockDagInfo();
        const have = spendable(
          await utxosOf(rpc, workers[label].primary.address),
          BigInt(dagNow.virtualDaaScore),
          maturity,
        );
        const sum = have.reduce((acc, entry) => acc + entry.amount, 0n);
        if (sum >= MIN_READY) {
          ready = true;
          break;
        }
        await new Promise((resolve) => setTimeout(resolve, 1000));
      }
      if (!ready) throw new Error('worker was not funded before the deadline');
    }

    const startDag = await rpc.getBlockDagInfo();
    const startHash = String(startDag.sink);
    const startDaa = BigInt(startDag.virtualDaaScore);

    const specs = [
      { label: 'commit', kind: 1, file: 'commitment-blob.txt', payLabel: 'name', bucket: 'low' },
      { label: 'name', kind: 2, file: 'name-anchor.json', payLabel: 'self', bucket: 'normal' },
      { label: 'hunt', kind: 3, file: 'hunt-subset.json', payLabel: 'self', bucket: 'priority' },
      { label: 'app', kind: 4, file: 'payment-intent.json', payLabel: 'commit', bucket: 'normal' },
    ];

    const privateLog = [];
    const submitted = [];
    for (const spec of specs) {
      const document = fs.readFileSync(path.join(offchainDir, spec.file));
      const payload = buildPayload(spec.kind, document);
      if (!matches(payload, document)) throw new Error('payload does not match document');
      const worker = workers[spec.label];
      const dagNow = await rpc.getBlockDagInfo();
      const entries = spendable(
        await utxosOf(rpc, worker.primary.address),
        BigInt(dagNow.virtualDaaScore),
        maturity,
      );
      let to = worker.change.address;
      if (spec.payLabel === 'name') to = workers.name.primary.address;
      if (spec.payLabel === 'commit') to = workers.commit.primary.address;
      const started = Date.now();
      const sent = await send(kaspa, rpc, {
        key: worker.primary.key,
        from: worker.primary.address,
        to,
        amount: PAY_SOMPI,
        payload,
        feeRate: buckets[spec.bucket],
        entries,
      });
      privateLog.push({ label: spec.label, txid: sent.txid, submitMs: started });
      submitted.push({
        label: spec.label,
        kind: spec.kind,
        file: spec.file,
        bucket: spec.bucket,
        feerate: buckets[spec.bucket],
        estimatorSeconds: bucketSeconds[spec.bucket],
        submitMs: started,
        feeSompi: sent.feeSompi,
        mass: sent.mass,
        payloadBytes: payload.length,
        txid: sent.txid.toLowerCase(),
      });
    }

    fs.mkdirSync(secretsDir, { recursive: true });
    fs.writeFileSync(path.join(secretsDir, 'submitted.json'), JSON.stringify(privateLog, null, 2));

    const ourIds = new Set(submitted.map((row) => row.txid));
    let found = null;
    const observeDeadline = Date.now() + 120_000;
    while (Date.now() < observeDeadline) {
      found = await classify(rpc, startHash, ourIds);
      if (found.ours.length === ourIds.size) break;
      await new Promise((resolve) => setTimeout(resolve, 1000));
    }
    const observedAt = Date.now();

    const byId = new Map(found.ours.map((row) => [row.id, row.accepting]));
    const records = [];
    for (const row of submitted) {
      const accepting = byId.get(row.txid) || null;
      const header = accepting ? await headerOf(rpc, accepting) : null;
      const fee = row.feeSompi != null ? Number(row.feeSompi) : null;
      const mass = row.mass != null ? Number(row.mass) : null;
      records.push({
        label: row.label,
        kind: row.kind,
        file: row.file,
        bucket: row.bucket,
        requestedFeerateSompiPerGram: row.feerate,
        estimatorSeconds: row.estimatorSeconds,
        feeSompi: fee,
        mass,
        paidFeerateSompiPerGram: fee != null && mass ? fee / mass : null,
        payloadBytes: row.payloadBytes,
        mined: Boolean(accepting),
        wallClockSeconds: accepting ? (observedAt - row.submitMs) / 1000 : null,
        headerDeltaSeconds: header ? (Number(header.timestamp) - row.submitMs) / 1000 : null,
        daaDistance: header ? Number(header.daa - startDaa) : null,
      });
    }

    const after = await rpc.getInfo();
    let mempoolMin = Number(after.mempoolSize);
    const drainDeadline = Date.now() + 30_000;
    while (Date.now() < drainDeadline) {
      const sample = await rpc.getInfo();
      mempoolMin = Math.min(mempoolMin, Number(sample.mempoolSize));
      if (mempoolMin === 0) break;
      await new Promise((resolve) => setTimeout(resolve, 5000));
    }
    const endInfo = await rpc.getInfo();

    const result = {
      study: 'drafts-02-05-06-classroom',
      runner: 'desktop-grok-build',
      networkId: 'testnet-14',
      serverVersion: String(info.serverVersion),
      syncedAtStart: Boolean(info.isSynced),
      syncedAtEnd: Boolean(endInfo.isSynced),
      nodeAnsweredAtEnd: true,
      evidence: 'getVirtualChainFromBlock',
      nodes: 1,
      dualNodeIntersection: false,
      coinbaseExcluded: true,
      workerOverlap: 0,
      ourMined: records.filter((row) => row.mined).length,
      ourSubmitted: records.length,
      externalNonCoinbaseInWindow: found.external,
      addedBlocksRead: found.blocksRead,
      addedBlocksInWindow: found.addedBlocks,
      reorgBlocksInWindow: found.removed,
      mempoolBefore: Number(before.mempoolSize),
      mempoolAfter: Number(endInfo.mempoolSize),
      mempoolMinDuringDrainWait: mempoolMin,
      diskFreeGb: free == null ? null : Number(free / 1_000_000_000n),
      diskFloorGb: 15,
      records,
      note: 'Single-node count on the desktop synced node. External non-coinbase transactions in the window are excluded from ourMined. Addresses and transaction ids stayed local.',
    };
    fs.mkdirSync(path.dirname(outPath), { recursive: true });
    fs.writeFileSync(outPath, JSON.stringify(result, null, 2));
    process.stdout.write('classroom run wrote a sanitized result\n');
    process.stdout.write('ourMined ' + result.ourMined + ' external ' + result.externalNonCoinbaseInWindow + '\n');
  } finally {
    await rpc.disconnect();
  }
}

main().catch((err) => {
  process.stderr.write(publicError(err) + '\n');
  process.exit(1);
});
