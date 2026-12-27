// The same sums as sip/replay.py. A test checks that both agree.
export function yearly(worth) { // worth[i]: what one rupee put in at month i has become
  const n = worth.length, total = worth.reduce((a, b) => a + b, 0); let lo = -.05, hi = .1;
  for (let k = 0; k < 40; k++) { const mid = (lo + hi) / 2; let s = 0, g = 1; for (let i = 0; i < n; i++) { g *= 1 + mid; s += g } if (s < total) lo = mid; else hi = mid }
  return (1 + lo) ** 12 - 1;
}
export function replay(fund, start, years) { const n = years * 12, w = fund.nav.slice(start, start + n), end = fund.nav[start + n], worth = w.map(v => end / v); return { rate: yearly(worth), times: worth.reduce((a, b) => a + b, 0) / n } }
