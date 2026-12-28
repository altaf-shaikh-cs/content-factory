// Runs inside the rendered page: fits headlines, draws the ring, and measures what a reader would get.
/* global document, getComputedStyle, NodeFilter */
const all = (root, q) => [...root.querySelectorAll(q)];

function fit(el) {
  const min = Number(el.dataset.min);
  let size = Number(el.dataset.max);
  const over = () => {
    const limit = parseFloat(getComputedStyle(el).maxHeight) || el.clientHeight;
    return el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > limit + size * 0.12;
  };
  for (; size >= min; size -= 2) { el.style.fontSize = `${size}px`; if (!over()) return; }
  el.dataset.nofit = 'true';
}

function ring(slide) {
  const svg = slide.querySelector('.pen');
  const parts = all(slide, '.ring').map((e) => e.getBoundingClientRect());
  if (!parts.length) return;
  const o = slide.getBoundingClientRect();
  const l = Math.min(...parts.map((r) => r.left)) - o.left;
  const r = Math.max(...parts.map((q) => q.right)) - o.left;
  const t = Math.min(...parts.map((q) => q.top)) - o.top;
  const b = Math.max(...parts.map((q) => q.bottom)) - o.top;
  if (parts.length === 1) {
    // one word on one line: underlined twice, the second pass shorter
    const y = b - (b - t) * 0.1, w = r - l;
    svg.innerHTML = `<path d="M${l - 4} ${y + 2} Q${l + w * 0.5} ${y - 5} ${r + 4} ${y}"/><path d="M${r - 6} ${y + 13} Q${l + w * 0.6} ${y + 9} ${l + w * 0.3} ${y + 14}"/>`;
    return;
  }
  // a column of them: circled, starting past the top and overshooting the start
  const L = l - 18, R = r + 34, T = t - 6, B = b + 12, w = R - L, k = Math.min(w, B - T) * 0.28;
  svg.innerHTML = `<path d="M${L + w * 0.8} ${T - 9} C${L + w * 0.3} ${T - 13},${L - 6} ${T + k * 0.2},${L - 2} ${T + k}
    L${L + 4} ${B - k} C${L + 4} ${B + 6},${L + w * 0.35} ${B + 10},${L + w * 0.55} ${B + 4}
    C${R + 4} ${B},${R + 8} ${B - k * 0.6},${R + 2} ${B - k} L${R - 6} ${T + k} C${R - 8} ${T + 4},${L + w * 0.6} ${T - 6},${L + w * 0.34} ${T + 4}"/>`;
}

const rgb = (c) => (c.match(/[\d.]+/g) || []).map(Number);
const lum = ([r, g, b]) => [r, g, b].map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; })
  .reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0);
function contrast(el) {
  let bg = el;
  while (bg && (rgb(getComputedStyle(bg).backgroundColor)[3] === 0)) bg = bg.parentElement;
  const a = lum(rgb(getComputedStyle(el).color)), b = lum(bg ? rgb(getComputedStyle(bg).backgroundColor) : [255, 255, 255]);
  return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
}

function measure(slide) {
  const o = slide.getBoundingClientRect();
  const texts = [];
  const blocks = all(slide, 'h1,p,li,pre,figcaption');
  const walk = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) {
    const node = walk.currentNode, el = node.parentElement;
    if (!node.data.trim() || el.closest('[data-draw]')) continue;
    const range = document.createRange(); range.selectNodeContents(node);
    const size = parseFloat(getComputedStyle(el).fontSize);
    const role = el.closest('[data-headline]') ? 'headline' : el.closest('[data-artefact]') ? 'artefact'
      : el.closest('.who,.foot') ? 'signature' : 'reading';
    for (const r of range.getClientRects()) {
      // the ink of a line, not its line box
      const mid = (r.top + r.bottom) / 2 - o.top;
      texts.push({ text: node.data.trim(), role, size, contrast: contrast(el), l: r.left - o.left, r: r.right - o.left, t: mid - size * 0.36, b: mid + size * 0.36, block: blocks.indexOf(el.closest('h1,p,li,pre,figcaption')) });
    }
  }
  const inks = all(slide, '[data-ink]').map((e) => { const r = e.getBoundingClientRect(); return { what: String(e.className?.baseVal ?? e.className), l: r.left - o.left, r: r.right - o.left, t: r.top - o.top, b: r.bottom - o.top }; });
  const drawn = all(slide, 'svg[data-draw] :is(path,circle)').map((e) => { const r = e.getBoundingClientRect(); return { t: r.top - o.top, b: r.bottom - o.top }; });
  const h = slide.querySelector('[data-headline]');
  const say = h.dataset.say || h.innerText;
  const reading = all(slide, 'p,li,figcaption').filter((e) => !e.closest('.who,.foot,[data-draw],[data-artefact]')).map((e) => e.innerText).join(' ');
  return {
    shape: slide.dataset.shape, first: slide.dataset.first === 'true', headlines: all(slide, '[data-headline]').length,
    headline: say.replace(/\s+/g, ' ').trim(), headlineSize: parseFloat(getComputedStyle(h).fontSize), nofit: h.dataset.nofit === 'true',
    reading: reading.replace(/\s+/g, ' ').trim(), handle: texts.some((t) => t.text.includes('@teachmebro')),
    picture: !!slide.querySelector('[data-draw],[data-artefact],.index b'), broken: all(slide, 'img').filter((i) => !i.naturalWidth).length, texts, inks, drawn,
  };
}

function hasFont(name) {
  const c = document.createElement('canvas').getContext('2d');
  const w = (f) => { c.font = `700 80px ${f}`; return c.measureText('Wagmi 0123 @ql').width; };
  return ['monospace', 'serif'].some((g) => w(`"${name}", ${g}`) !== w(g));
}

window.built = (async () => {
  await document.fonts.ready;
  await Promise.all(all(document, 'img').map((i) => i.decode().catch(() => {})));
  all(document, '.fit').forEach(fit);
  const slides = all(document, '.slide');
  slides.forEach(ring);
  return { fonts: ['Space Grotesk', 'Inter', 'JetBrains Mono'].filter((f) => !hasFont(f)), slides: slides.map(measure) };
})();
