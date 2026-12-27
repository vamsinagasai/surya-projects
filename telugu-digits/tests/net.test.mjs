import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { unpack, scores, chances } from '../web/net.js';
const at = f => new URL(f, import.meta.url), info = JSON.parse(readFileSync(at('../web/model.json'))), bin = readFileSync(at('../web/model.bin'));
const layers = unpack(info, bin.buffer.slice(bin.byteOffset, bin.byteOffset + bin.length));
test('the browser gives the same scores as PyTorch', () => {
  const same = JSON.parse(readFileSync(at('same-answers.json'))); assert.equal(same.ink.length, 10);
  same.ink.forEach((ink, i) => scores(layers, Float32Array.from(ink, v => v / 255)).forEach((s, k) => assert.ok(Math.abs(s - same.scores[i][k]) < 2e-3, `${i} ${k}`)));
});
test('chances add up to one', () => assert.ok(Math.abs(chances([3, 1, -900, 40]).reduce((a, b) => a + b) - 1) < 1e-9));
