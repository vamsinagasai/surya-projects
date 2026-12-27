import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { yearly, replay } from '../web/replay.js';
const read = f => JSON.parse(readFileSync(new URL(f, import.meta.url))), D = read('../web/data.json');
test('the browser gets the same returns as Python', () => { for (const s of read('same-answers.json')) for (const f of D.funds) assert.ok(Math.abs(replay(f, D.months.indexOf(s.start), s.years).rate - s.returns[f.code]) < 2e-5, f.name) });
test('a flat price returns nothing', () => assert.ok(Math.abs(yearly(Array(60).fill(1))) < 1e-9));
test('one percent a month is 12.68% a year', () => assert.ok(Math.abs(yearly(Array.from({ length: 36 }, (_, i) => 1.01 ** (36 - i))) - (1.01 ** 12 - 1)) < 1e-9));
