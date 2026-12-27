// Builds the same clues as godavari/features.py and runs the trained models.
export function clues(flow, rain, day, places) { // flow: 7+ days, rain[place]: 30 days, both ending on `day`
  const x = [], back = (a, k) => a[a.length - 1 - k];
  for (let k = 0; k < 7; k++) x.push(Math.log(back(flow, k)));
  for (const p of places) {
    for (let k = 0; k < 5; k++) x.push(Math.log1p(back(rain[p], k)));
    x.push(Math.log1p(rain[p].slice(-30).reduce((a, b) => a + b, 0)));
  }
  const n = Math.round((day - Date.UTC(day.getUTCFullYear(), 0, 1)) / 864e5) + 1, turn = n * 2 * Math.PI / 365.25;
  return [...x, Math.sin(turn), Math.cos(turn)];
}
const line = (d, x) => d.w.reduce((s, w, i) => s + w * x[i], d.b);
const trees = (d, x) => d.trees.reduce((s, t) => { let n = t[0]; while (n[0] !== -1) n = t[x[n[0]] <= n[1] ? n[2] : n[3]]; return s + n[1] }, d.base);
const wet = d => { const m = d.getUTCMonth() + 1; return m >= 6 && m <= 10 };
export const after = (day, n) => new Date(+day + n * 864e5);
export function forecast(model, flow, rain, day) {
  const x = clues(flow, rain, day, Object.keys(model.places)), today = flow.at(-1);
  return model.days.map((d, i) => today * Math.exp(d.use === 'ridge' ? line(d, x) : d.use === 'trees' ? trees(d, x) : (line(d, x) + trees(d, x)) / 2));
}
export function band(model, guess, day) { return guess.map((g, i) => (wet(after(day, i + 1)) ? model.days[i].wet : model.days[i].dry).map(e => g * Math.exp(e))) }
