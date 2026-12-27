// The trained network, run step by step in plain JavaScript. No libraries.
export async function load(base = '.') {
  const [info, bin] = await Promise.all([fetch(`${base}/model.json`).then(r => r.json()), fetch(`${base}/model.bin`).then(r => r.arrayBuffer())]);
  return { info, layers: unpack(info, bin) };
}
export function unpack(info, bin) {
  const all = new Float32Array(bin), size = s => s.reduce((a, b) => a * b, 1), out = [];
  for (let i = 0; i < info.layers.length; i += 2) {
    const [w, b] = [info.layers[i], info.layers[i + 1]];
    out.push({ shape: w.shape, w: all.subarray(w.at, w.at + size(w.shape)), b: all.subarray(b.at, b.at + b.shape[0]) });
  }
  return out;
}
// 3x3 filters, then keep the positives, then keep the largest of every 2x2 block
function look(x, chans, side, { shape: [out], w, b }) {
  const y = new Float32Array(out * side * side), half = side / 2, z = new Float32Array(out * half * half);
  for (let o = 0; o < out; o++) for (let r = 0; r < side; r++) for (let c = 0; c < side; c++) {
    let sum = b[o];
    for (let i = 0; i < chans; i++) for (let dr = -1; dr < 2; dr++) for (let dc = -1; dc < 2; dc++) {
      const rr = r + dr, cc = c + dc;
      if (rr >= 0 && cc >= 0 && rr < side && cc < side) sum += x[(i * side + rr) * side + cc] * w[((o * chans + i) * 3 + dr + 1) * 3 + dc + 1];
    }
    const v = Math.max(0, sum), at = (o * half + (r >> 1)) * half + (c >> 1);
    y[(o * side + r) * side + c] = v; z[at] = Math.max(z[at], v);
  }
  return z;
}
export function scores(layers, ink) {
  let x = ink, chans = 1, side = 32;
  for (const l of layers.slice(0, -1)) { x = look(x, chans, side, l); chans = l.shape[0]; side /= 2 }
  const { w, b } = layers.at(-1);
  return Array.from(b, (v, o) => { for (let i = 0; i < x.length; i++) v += x[i] * w[o * x.length + i]; return v });
}
export function chances(s) { const m = Math.max(...s), e = s.map(v => Math.exp(v - m)), t = e.reduce((a, b) => a + b); return e.map(v => v / t) }
