// Copies the shared look into each project, so every folder works on its own.
import { copyFileSync, mkdirSync } from 'node:fs';
const root = new URL('..', import.meta.url).pathname;
for (const p of ['telugu-digits', 'godavari-watch', 'ask-constitution', 'sip-replay']) {
  mkdirSync(`${root}${p}/web/brand`, { recursive: true });
  for (const f of ['brand.css', 'robot.js', 'page.js']) copyFileSync(`${root}brand/${f}`, `${root}${p}/web/brand/${f}`);
}
