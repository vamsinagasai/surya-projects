// A pad to write on. It turns your strokes into the 32x32 pictures the network learned from.
import { load, scores, chances } from './net.js';
export const DIGITS = [...'౦౧౨౩౪౫౬౭౮౯'], NAMES = ['sunna', 'okati', 'rendu', 'moodu', 'nalugu', 'aidu', 'aaru', 'edu', 'enimidi', 'tommidi'];
export function picture(strokes) {
  const all = strokes.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  if (Math.max(x1 - x0, y1 - y0) < 18) return null;
  const c = document.createElement('canvas'); c.width = c.height = 32;
  const g = c.getContext('2d', { willReadFrequently: true });
  g.lineWidth = 2.6; g.lineCap = g.lineJoin = 'round';
  // The lessons were pictures cropped tight and stretched to a square, so do the same here.
  const X = v => 1.3 + 29.4 * (v - x0) / Math.max(x1 - x0, 12), Y = v => 1.3 + 29.4 * (v - y0) / Math.max(y1 - y0, 12);
  for (const s of strokes) { g.beginPath(); g.moveTo(X(s[0][0]), Y(s[0][1])); for (const p of s) g.lineTo(X(p[0]), Y(p[1])); if (s.length === 1) g.lineTo(X(s[0][0]) + .1, Y(s[0][1])); g.stroke() }
  const d = g.getImageData(0, 0, 32, 32).data;
  return Float32Array.from({ length: 1024 }, (_, i) => d[i * 4 + 3] / 255);
}
export async function pad(canvas, { base = '.', onGuess, onStart }) {
  const net = await load(base), g = canvas.getContext('2d'); let strokes = [], now = null, from = null;
  const size = () => { const r = canvas.getBoundingClientRect(), k = devicePixelRatio || 1; if (!r.width) return; canvas.width = r.width * k; canvas.height = r.height * k; g.setTransform(k * r.width / 300, 0, 0, k * r.height / 300, 0, 0); paint() };
  const paint = () => {
    g.clearRect(0, 0, 300, 300); g.strokeStyle = '#10233a'; g.lineWidth = 13; g.lineCap = g.lineJoin = 'round';
    for (const s of strokes) { g.beginPath(); g.moveTo(...s[0]); s.forEach(p => g.lineTo(...p)); if (s.length === 1) g.lineTo(s[0][0] + .1, s[0][1]); g.stroke() }
  };
  const at = e => { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left) * 300 / r.width, (e.clientY - r.top) * 300 / r.height] };
  const guess = () => { const pic = strokes.length && picture(strokes); if (!pic) return onGuess(null); const p = chances(scores(net.layers, pic)), best = p.indexOf(Math.max(...p)); onGuess({ digit: best, sure: p[best], chances: p }) };
  canvas.addEventListener('pointerdown', e => { if (e.button || from !== null) return; from = e.pointerId; canvas.setPointerCapture(from); now = [at(e)]; strokes.push(now); onStart?.(); paint(); e.preventDefault() });
  canvas.addEventListener('pointermove', e => { if (e.pointerId !== from) return; for (const c of e.getCoalescedEvents?.().length ? e.getCoalescedEvents() : [e]) now.push(at(c)); paint() });
  const end = e => { if (e.pointerId !== from) return; from = now = null; guess() };
  canvas.addEventListener('pointerup', end); canvas.addEventListener('pointercancel', end);
  addEventListener('resize', size); size();
  return { info: net.info, clear() { strokes = []; paint(); guess() }, undo() { strokes.pop(); paint(); guess() }, draw(s) { strokes = s; paint(); guess() } };
}
