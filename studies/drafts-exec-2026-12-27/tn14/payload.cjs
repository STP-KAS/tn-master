'use strict';

const crypto = require('crypto');

const MAGIC = Buffer.from('KDES');
const VERSION = 1;
const PAYLOAD_LEN = 38;

function buildPayload(kind, document) {
  if (!Number.isInteger(kind) || kind < 1 || kind > 4) {
    throw new Error('kind');
  }
  const digest = crypto.createHash('sha256').update(document).digest();
  if (digest.length !== 32) {
    throw new Error('digest');
  }
  const payload = Buffer.concat([MAGIC, Buffer.from([VERSION, kind]), digest]);
  if (payload.length !== PAYLOAD_LEN) {
    throw new Error('length');
  }
  return payload;
}

function matches(payload, document) {
  if (payload.length !== PAYLOAD_LEN) return false;
  if (!payload.subarray(0, 4).equals(MAGIC)) return false;
  if (payload[4] !== VERSION) return false;
  const digest = crypto.createHash('sha256').update(document).digest();
  return payload.subarray(6).equals(digest);
}

module.exports = { MAGIC, VERSION, PAYLOAD_LEN, buildPayload, matches };
