import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { clues, forecast, band } from '../web/model.js';
const read = f => JSON.parse(readFileSync(new URL(f, import.meta.url))), model = read('../web/model.json'), same = read('same-answers.json'), day = new Date(same.day + 'T00:00Z');
test('the browser builds the same clues as Python', () => clues(same.flow, same.rain, day, Object.keys(model.places)).forEach((v, i) => assert.ok(Math.abs(v - same.features[i]) < 1e-5, model.features[i])));
test('and makes the same forecast', () => forecast(model, same.flow, same.rain, day).forEach((v, i) => assert.ok(Math.abs(v / same.guess[i] - 1) < 2e-3, `day ${i + 1}: ${v} ${same.guess[i]}`)));
test('the forecast sits inside its own range', () => { const g = forecast(model, same.flow, same.rain, day); band(model, g, day).forEach(([lo, hi], i) => assert.ok(lo < g[i] && g[i] < hi)) });
