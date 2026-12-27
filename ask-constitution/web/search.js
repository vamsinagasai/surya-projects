// The same search as ask/search.py. A test checks that both give the same answers.
const STOP = new Set('a an and are as at be by can could did do does for from has have how i if in is it its me my of on or our shall should so such that the their them then there these they this those to us was we were what when where which who whom why will with would you your happens get am any about'.split(' '));
const ENDS = [['ies', 'y'], ['sses', 'ss'], ['ing', ''], ['ed', ''], ['es', 'e'], ['s', '']];
const stem = w => { for (const [e, n] of ENDS) if (w.endsWith(e) && w.length - e.length >= 3 && !w.endsWith('ss')) return w.slice(0, -e.length) + n; return w };
export const words = t => (t.toLowerCase().match(/[a-z0-9]+/g) || []).filter(w => !STOP.has(w)).map(stem);
export class Search {
  constructor(index) {
    Object.assign(this, index); const raw = Uint8Array.from(atob(index.vectors), c => c.charCodeAt(0)); this.v = new Int8Array(raw.buffer); this.dim = this.v.length / this.docs.length;
    this.len = this.docs.map((_, i) => { let s = 0; for (let k = 0; k < this.dim; k++) s += this.v[i * this.dim + k] ** 2; return Math.sqrt(s) });
    this.bags = this.docs.map(d => { const m = new Map(); for (const w of words(`${d.title}. ${d.text}`)) m.set(w, (m.get(w) || 0) + 1); return m });
    this.size = this.bags.map(b => [...b.values()].reduce((a, b) => a + b, 0)); this.mean = this.size.reduce((a, b) => a + b) / this.size.length;
    this.seen = new Map(); for (const b of this.bags) for (const w of b.keys()) this.seen.set(w, (this.seen.get(w) || 0) + 1);
  }
  byWords(q, k = 1.4, b = .7) {
    const out = new Float64Array(this.docs.length);
    for (const w of new Set(words(q))) { const n = this.seen.get(w); if (!n) continue; const idf = Math.log(1 + (this.docs.length - n + .5) / (n + .5));
      this.bags.forEach((d, i) => { const f = d.get(w); if (f) out[i] += idf * f * (k + 1) / (f + k * (1 - b + b * this.size[i] / this.mean)) }) }
    return out;
  }
  rare = w => Math.log(1 + this.docs.length / ((this.seen.get(w) || 0) + 1));
  byMeaning(vec) { return Float64Array.from(this.docs, (_, i) => { let s = 0; for (let k = 0; k < this.dim; k++) s += this.v[i * this.dim + k] * vec[k]; return s / this.len[i] }) }
  find(q, vec, k = 5) {
    const w = this.byWords(q), top = Math.max(...w, 8), m = vec && this.byMeaning(vec), s = m ? w.map((v, i) => (1 - this.weight) * v / top + this.weight * m[i]) : w;
    const seen = new Set(), out = []; for (const i of [...s.keys()].sort((a, b) => s[b] - s[a] || a - b)) { if (s[i] <= 0) break; if (!seen.has(this.docs[i].id)) { seen.add(this.docs[i].id); out.push({ ...this.docs[i], score: s[i] }) } if (out.length === k) break }
    return { hits: out, unsure: m ? Math.max(...m) < this.line : !out.length };
  }
}
// The line that shares the rarest words with the question. `rare` says how much a word counts.
export function bestLine(q, text, rare = () => 1) {
  const want = new Set(words(q)); let best = -1, top = 0;
  text.split('\n').forEach((l, i) => { let n = 0; for (const w of new Set(words(l))) if (want.has(w)) n += rare(w); if (n > top) { top = n; best = i } });
  return best;
}
