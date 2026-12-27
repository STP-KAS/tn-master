'use strict';

/**
 * Tooling follow-up. The first classroom run asked the node for three
 * buckets and got the same feerate back. This run sets 1, 100, and 1000
 * sompi/gram explicitly, one worker each, and records what was mined.
 * Same sanitization rules as run-classroom.cjs.
 */

const fs = require('fs');
const path = require('path');
const { buildPayload, matches } = require('./payload.cjs');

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

function derive(kaspa, phrase, index) {
  const gen = new kaspa.PrivateKeyGenerator(
    new kaspa.XPrv(new kaspa.Mnemonic(phrase).toSeed('')),
    false,
    0n,
  );
  const key = gen.receiveKey(index);
  return { key, address: key.toAddress('testnet-14').toString() };
}

async function classify(rpc, startHash, ourIds) {
  const chain = await rpc.getVirtualChainFromBlock({
    startHash,
    includeAcceptedTransactionIds: true,
  });
  const accepting = new Map();
  for (const row of chain.acceptedTransactionIds || []) {
    for (const id of row.acceptedTransactionIds || []) {
      accepting.set(String(id).toLowerCase(), String(row.acceptingBlockHash || ''));
    }
  }
  const blockHashes = chain.addedChainBlockHashes || [];
  const coinbase = new Set();
  const cap = Math.min(blockHashes.length, 1500);
  for (let i = 0; i < cap; i += 1) {
    const block = await rpc.getBlock({ hash: blockHashes[i], includeTransactions: true });
    for (const tx of (block.block && block.block.transactions) || []) {
      const id = tx.verboseData && tx.verboseData.transactionId
        ? String(tx.verboseData.transactionId).toLowerCase()
        : '';
      if ((tx.inputs || []).length === 0 && id) coinbase.add(id);
    }
  }
  let external = 0;
  for (const id of accepting.keys()) {
    if (!coinbase.has(id) && !ourIds.has(id)) external += 1;
  }
  return {
    accepting,
    external,
    removed: (chain.removedChainBlockHashes || []).length,
    addedBlocks: blockHashes.length,
  };
}

async function main() {
  const kaspa = require(must('KASPA_SDK'));
  const rpc = new kaspa.RpcClient({
    url: must('TN14_WRPC_URL'),
    encoding: kaspa.Encoding.Borsh,
    networkId: 'testnet-14',
  });
  const secretsDir = must('SECRETS_DIR');
  const offchainDir = must('OFFCHAIN_DIR');
  const phrases = JSON.parse(fs.readFileSync(path.join(secretsDir, 'workers.json'), 'utf8'));
  const plan = [
    { label: 'commit', feerate: 1 },
    { label: 'name', feerate: 100 },
    { label: 'hunt', feerate: 1000 },
  ];
  await rpc.connect();
  try {
    const info = await rpc.getServerInfo();
    if (String(info.networkId) !== 'testnet-14' || !info.isSynced) {
      throw new Error('node is not a synced TN14');
    }
    const document = fs.readFileSync(path.join(offchainDir, 'commitment-blob.txt'));
    const payload = buildPayload(1, document);
    if (!matches(payload, document)) throw new Error('payload mismatch');
    const start = await rpc.getBlockDagInfo();
    const startHash = String(start.sink);
    const startDaa = BigInt(start.virtualDaaScore);
    const rows = [];
    for (const item of plan) {
      const worker = derive(kaspa, phrases[item.label], 0);
      const change = derive(kaspa, phrases[item.label], 1);
      const utxo = await rpc.getUtxosByAddresses({ addresses: [worker.address] });
      const entries = (utxo.entries || []).map(plain).filter((entry) => !entry.isCoinbase);
      const started = Date.now();
      let outcome = { ok: false, error: null, feeSompi: null, mass: null, txid: null };
      try {
        const generator = new kaspa.Generator({
          entries,
          changeAddress: worker.address,
          outputs: [{ address: change.address, amount: 10_000_000n }],
          priorityFee: 0n,
          payload,
          networkId: 'testnet-14',
          feeRate: item.feerate,
        });
        const pending = await generator.next();
        if (!pending) throw new Error('no transaction');
        pending.sign([worker.key]);
        outcome.txid = String(await pending.submit(rpc)).toLowerCase();
        outcome.ok = true;
        outcome.feeSompi = pending.feeAmount != null ? Number(pending.feeAmount) : null;
        outcome.mass = pending.mass != null ? Number(pending.mass) : null;
      } catch (err) {
        outcome.error = publicError(err);
      }
      rows.push({ ...item, submitMs: started, ...outcome });
    }

    const wanted = new Set(rows.filter((row) => row.txid).map((row) => row.txid));
    const seenAt = new Map();
    const deadline = Date.now() + 90_000;
    let last = null;
    while (Date.now() < deadline && seenAt.size < wanted.size) {
      last = await classify(rpc, startHash, wanted);
      const now = Date.now();
      for (const id of wanted) {
        if (last.accepting.has(id) && !seenAt.has(id)) seenAt.set(id, now);
      }
      if (seenAt.size === wanted.size) break;
      await new Promise((resolve) => setTimeout(resolve, 500));
    }
    if (!last) last = await classify(rpc, startHash, wanted);

    const end = await rpc.getInfo();
    const result = {
      study: 'draft01-feerate-tooling-followup',
      runner: 'desktop-grok-build',
      networkId: 'testnet-14',
      serverVersion: String(info.serverVersion),
      evidence: 'getVirtualChainFromBlock',
      nodes: 1,
      dualNodeIntersection: false,
      coinbaseExcluded: true,
      why: 'The classroom run read low, normal, and priority buckets and all three came back as the same feerate. This follow-up sets the feerate in the generator instead.',
      externalNonCoinbaseInWindow: last.external,
      reorgBlocksInWindow: last.removed,
      addedBlocksInWindow: last.addedBlocks,
      mempoolAtEnd: Number(end.mempoolSize),
      nodeAnsweredAtEnd: true,
      records: rows.map((row) => ({
        label: row.label,
        requestedFeerateSompiPerGram: row.feerate,
        submitAccepted: row.ok,
        reject: row.error,
        feeSompi: row.feeSompi,
        mass: row.mass,
        paidFeerateSompiPerGram: row.feeSompi != null && row.mass ? row.feeSompi / row.mass : null,
        mined: row.txid ? seenAt.has(row.txid) : false,
        wallClockSeconds: row.txid && seenAt.has(row.txid) ? (seenAt.get(row.txid) - row.submitMs) / 1000 : null,
        daaDistance: null,
      })),
    };
    // DAA distance for mined rows.
    for (const record of result.records) {
      const source = rows.find((row) => row.label === record.label);
      if (!source || !source.txid || !seenAt.has(source.txid)) continue;
      const hash = last.accepting.get(source.txid);
      if (!hash) continue;
      const block = await rpc.getBlock({ hash, includeTransactions: false });
      record.daaDistance = Number(BigInt(block.block.header.daaScore) - startDaa);
      record.headerDeltaSeconds = (Number(block.block.header.timestamp) - source.submitMs) / 1000;
    }
    const outPath = process.env.FEERATE_OUT || path.join(secretsDir, 'feerate.public.json');
    fs.writeFileSync(outPath, JSON.stringify(result, null, 2));
    process.stdout.write('feerate follow-up wrote a sanitized result\n');
    process.stdout.write(result.records.map((row) => row.label + ' mined=' + row.mined + ' accepted=' + row.submitAccepted).join(' ') + '\n');
  } finally {
    await rpc.disconnect();
  }
}

main().catch((err) => {
  process.stderr.write(publicError(err) + '\n');
  process.exit(1);
});
