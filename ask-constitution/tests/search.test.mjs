import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { Search, words, bestLine } from '../web/search.js';
const read = f => JSON.parse(readFileSync(new URL(f, import.meta.url))), S = new Search(read('../web/index.json'));
test('the browser finds the same Articles as Python', () => { for (const s of read('same-answers.json')) assert.deepEqual(S.find(s.q, s.vector).hits.map(h => h.id), s.top, s.q) });
test('nonsense gets no answer from word search', () => assert.equal(S.find('zzzz qqqq').unsure, true));
test('word endings are trimmed', () => assert.deepEqual(words('The duties of citizens'), ['duty', 'citizen']));
test('the marked line is the one that shares most words', () => assert.equal(bestLine('free education', 'one thing\nfree education for all\nfree'), 1));
