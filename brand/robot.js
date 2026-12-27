// Ravi, the robot with a small sun for an antenna. robot('joy') returns an SVG with every mood inside; data-mood picks one.
const INK = '#10233a', GLOW = '#8fe0ff';
const star = (x, y, s, f = '#ffd35c') => `<path transform="translate(${x} ${y}) scale(${s})" d="M0-13l3.800 8.300 9 1.100-6.700 6.100 1.800 8.900L0 7l-7.900 4.400 1.800-8.900-6.700-6.100 9-1.100z" fill="${f}" stroke="none"/>`;
const eyes = s => `<g class="look"><g class="blink">${s}</g></g>`;
const FACE = {
  happy: eyes('<path d="M101 136v13M153 136v13" stroke-width="9"/>') + '<path d="M114 164q13 11 26 0"/>',
  joy: '<path d="M91 148q10-15 20 0M143 148q10-15 20 0" stroke-width="5"/><path d="M109 160h36q-2 19-18 19t-18-19z" fill="#8fe0ff"/>',
  love: `<g class="beat">${star(101, 143, 1.35)}${star(153, 143, 1.35)}</g><path d="M112 166q15 12 30 0"/>`,
  wow: '<circle cx="101" cy="142" r="10"/><circle cx="153" cy="142" r="10"/><ellipse cx="127" cy="170" rx="7" ry="8"/>',
  wink: '<path d="M101 136v13" stroke-width="9"/><path d="M143 145q10-9 20 0" stroke-width="5"/><path d="M113 163q17 13 31-2"/>',
  think: '<g class="scan"><circle cx="101" cy="142" r="10"/><circle cx="153" cy="142" r="10"/><g fill="#8fe0ff" stroke="none"><circle cx="105" cy="139" r="4.500"/><circle cx="157" cy="139" r="4.500"/></g></g><path d="M115 168q12 6 24-2"/>',
  code: '<path d="M103 130l-12 12 12 12M151 130l12 12-12 12M134 126l-14 32"/><path class="cur" d="M112 172h30"/>',
  sad: '<path d="M101 140v11M153 140v11" stroke-width="9"/><path d="M90 130l17-6M164 130l-17-6M114 174q13-12 26 0"/>',
  sleep: '<path d="M91 144q10 9 20 0M143 144q10 9 20 0" stroke-width="5"/><path d="M121 168h12"/>',
  boot: '<path d="M84 132l12 11-12 11" stroke-width="5"/><path class="cur" d="M106 156h20" stroke-width="5"/>',
};
const EXTRA = {
  love: `<g class="up">${star(24, 86, .9)}</g><g class="up b">${star(234, 78, 1.1)}</g><g class="up c">${star(212, 46, .7)}</g>`,
  sleep: '<g class="up"><path d="M222 84h12l-12 14h12"/></g><g class="up b"><path d="M212 56h9l-9 11h9"/></g>',
  joy: '<path d="M34 88L20 74M54 74l-6-18M18 110l-13-4"/>',
  wow: '<path d="M44 82L28 66M210 82l16-16"/>',
  think: '<g class="up"><path d="M216 74q0-9 9-9t9 8q0 6-9 9v5M225 96h.1" stroke-width="4"/></g>',
};
const SUN = '<g class="sun"><path d="M127 30V20M127 74v10M105 52H95M149 52h10M111.400 36.400l-7-7M142.600 36.400l7-7M111.400 67.600l-7 7M142.600 67.600l7 7" stroke-width="4"/><circle cx="127" cy="52" r="15" fill="#ffd35c"/></g>';
const CAP = '<g class="cap"><path d="M92 84v15c0 6 16 10 35 10s35-4 35-10V84" fill="#1c6fd1"/><path d="M127 50L56 78l71 27 71-27z" fill="#1c6fd1"/><path d="M127 78l54 11v20"/><path d="M181 109l-7 17h14z" fill="#ffd35c"/></g>';
const BOARD = '<g><rect x="188" y="176" width="58" height="72" rx="6" fill="#fff"/><path d="M198 236v-16M211 236v-28M224 236v-20M237 236v-40" stroke="#1c6fd1" stroke-width="6"/></g>';

export function robot(mood = 'happy', { cls = '', cap = false, board = false, box = '0 10 256 288' } = {}) {
  const set = o => Object.entries(o).map(([k, v]) => `<g class="f f-${k}">${v}</g>`).join('');
  return `<svg class="bot ${cls}" data-mood="${mood}" viewBox="${box}" fill="none" stroke="${INK}" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<ellipse class="sh" cx="127" cy="290" rx="62" ry="6" fill="${INK}" stroke="none"/><g class="bod">
<path d="M106 262v22H92M148 262v22h14" stroke-width="6"/>
<g class="aL"><path d="M82 226C58 220 44 200 44 178" stroke-width="6"/><circle cx="44" cy="174" r="6" fill="#ffd35c"/></g><g class="aR"><path d="M172 226C196 220 210 200 210 178" stroke-width="6"/><circle cx="210" cy="174" r="6" fill="#ffd35c"/></g>
<path d="M116 194h22v18h-22z" fill="#fff"/><path d="M96 208h62a14 14 0 0 1 14 14v22a20 20 0 0 1-20 20h-50a20 20 0 0 1-20-20v-22a14 14 0 0 1 14-14z" fill="#8ccbf5"/><path d="M112 248v-9M122 248v-16M132 248v-12M142 248v-22" stroke="#fff" stroke-width="5"/>
<g class="head">${cap ? '' : '<path d="M127 98V74" stroke-width="5"/>' + SUN}
<path d="M36 128h12v44H36a8 8 0 0 1-8-8v-28a8 8 0 0 1 8-8zM206 128h12a8 8 0 0 1 8 8v28a8 8 0 0 1-8 8h-12z" fill="#ffd35c"/>
<rect x="44" y="98" width="166" height="102" rx="24" fill="#fff"/><rect x="58" y="112" width="138" height="74" rx="14" fill="#123456"/>
<g stroke="${GLOW}" stroke-width="4">${set(FACE)}</g>${cap ? CAP : ''}</g>${board ? BOARD : ''}${set(EXTRA)}</g></svg>`;
}
export const LOGO = `<svg viewBox="0 0 44 44" width="38" height="38" fill="none" stroke="${INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 14v-4M22 2v-.5M15 6h-.5M29 6h.5M17 1.500l-.5-.5M27 1.500l.5-.5"/><circle cx="22" cy="6.500" r="3.600" fill="#ffd35c"/><path d="M6 22H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h2M38 22h2a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-2" fill="#ffd35c"/><rect x="6" y="14" width="32" height="27" rx="8" fill="#fff"/><rect x="10.500" y="18.500" width="23" height="18" rx="4.500" fill="#123456"/><g stroke="${GLOW}"><path class="le" d="M17.500 24v3M26.500 24v3" stroke-width="2.800"/><path d="M19 31.500q3 2 6 0"/></g></svg>`;
