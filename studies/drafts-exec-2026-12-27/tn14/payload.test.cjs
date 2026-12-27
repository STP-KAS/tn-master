'use strict';

const assert = require('assert');
const { MAGIC, PAYLOAD_LEN, buildPayload, matches } = require('./payload.cjs');

const blob = Buffer.from('bulk stays off chain');
const payload = buildPayload(1, blob);
assert.strictEqual(payload.length, PAYLOAD_LEN);
assert.ok(payload.subarray(0, 4).equals(MAGIC));
assert.strictEqual(payload[4], 1);
assert.strictEqual(payload[5], 1);
assert.ok(matches(payload, blob));
assert.ok(!matches(payload, Buffer.from('other')));
assert.ok(!payload.includes(blob));
console.log('payload.test.cjs ok');
