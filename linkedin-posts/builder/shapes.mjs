// The shapes a slide can take. Each one is an argument that draws itself from the post's own data:
// marks are counted, stacks share one scale, a loop is drawn as many times as it runs.
// Text is HTML so it can be measured; drawings carry data-draw (not reading text) or data-ink (keep off the text).
import { existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

export const W = 1080;
export const H = 1350;
export const HANDLE = '@teachmebro';
const here = dirname(fileURLToPath(import.meta.url));
const logo = (name) => {
  const p = join(here, '../../brand/teachmebro', name);
  if (!existsSync(p)) throw new Error(`Logo missing: ${p}`);
  return pathToFileURL(p).href;
};

const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// *words* become the purple key words
const em = (s) => esc(s).replace(/\*([^*]+)\*/g, '<b class="key">$1</b>').replace(/\n/g, '<br>');
const need = (s, keys) => {
  for (const k of keys) if (s[k] === undefined || s[k] === '') throw new Error(`shape "${s.shape}" needs "${k}"`);
};
const head = (s, box, max, min) =>
  `<h1 class="fit" data-headline data-max="${max}" data-min="${min}" style="${box}">${em(s.headline)}</h1>`;

// Code or log lines at the largest size that fits the width, with one token ringed by pen.
// "ring" is where the token starts; "ringTo" is the character that ends it (else exactly "ring").
function typed({ lines, ring, ringTo }, max, min) {
  const longest = Math.max(...lines.map((l) => l.length));
  const size = Math.max(min, Math.min(max, 936 / (longest * 0.58)));
  const rows = lines.map((l) => {
    const at = ring ? l.indexOf(ring) : -1;
    if (at < 0) return esc(l);
    const token = ringTo ? l.slice(at).split(ringTo)[0] : ring;
    return `${esc(l.slice(0, at))}<b class="ring">${esc(token)}</b>${esc(l.slice(at + token.length))}`;
  });
  if (ring && !rows.some((r) => r.includes('class="ring"'))) throw new Error(`nothing to ring: "${ring}" is in none of the lines`);
  return `<pre data-artefact style="font-size:${size.toFixed(1)}px">${rows.join('\n')}</pre>`;
}

const SHAPES = {
  // Every unit is on the page. For "one of these is not like the others", or a count people underestimate.
  count(s) {
    need(s, ['headline', 'total', 'few', 'fewNote', 'restNote']);
    if (s.total > 1500) throw new Error('shape "count" draws every unit; above 1500 use "stack"');
    const mark = s.mark || '';
    const box = { w: 936, h: s.foot ? 560 : 620 };
    // widest type that lets every mark fit: try column counts, keep the largest
    const ratio = mark ? mark.length * 0.6 + 0.55 : 1.45;
    let best = { size: 0 };
    for (let cols = 1; cols <= s.total; cols++) {
      const rows = Math.ceil(s.total / cols);
      const size = Math.min(box.w / (cols * ratio), box.h / (rows * (mark ? 1.3 : 1.45)));
      if (size > best.size) best = { size, cols };
    }
    const at = new Set(s.at || Array.from({ length: s.few }, (_, i) => i));
    const cells = Array.from({ length: s.total }, (_, i) =>
      `<i class="${at.has(i) ? 'few' : ''}">${mark ? esc(mark) : ''}</i>`).join('');
    const tone = s.restTone === 'quiet' ? 'quiet' : 'bad';
    return `${head(s, 'left:72px;top:64px;width:936px;height:270px', 150, 92)}
      <div class="legend" style="left:72px;top:356px"><p class="key">${em(s.fewNote)}</p><p class="${tone}">${em(s.restNote)}</p></div>
      <div data-draw data-ink class="count ${mark ? 'words' : 'dots'} ${tone}" style="top:460px;height:${box.h}px;
        grid-template-columns:repeat(${best.cols},1fr);font-size:${best.size.toFixed(2)}px">${cells}</div>`;
  },

  // Two amounts in the same unit, on one scale. The headline sits in the room the smaller one frees.
  stack(s) {
    need(s, ['headline', 'unit', 'items']);
    if (s.items.length !== 2) throw new Error('shape "stack" compares exactly 2 items');
    const base = s.foot ? 1036 : 1130;
    const max = Math.max(...s.items.map((i) => i.n));
    const fits = (base - 226) / max;
    const step = fits >= 4 ? Math.floor(fits) : fits; // whole pixels, so every slice is the same
    const big = s.items[0].n >= s.items[1].n ? 0 : 1;
    const x = big === 0 ? [72, 604] : [72, 560];
    const w = big === 0 ? [440, 404] : [428, 448];
    const cols = s.items.map((it, i) => {
      const h = Math.max(it.n * step, 4);
      const tone = it.tone || (i === big ? 'bad' : 'good');
      const on = Math.round(step * 0.65);
      const fill = step >= 4 ? `repeating-linear-gradient(to top,currentColor 0 ${on}px,transparent ${on}px ${step}px)` : '';
      return `<div data-draw data-ink class="${tone}${fill ? '' : ' solid'}" style="position:absolute;left:${x[i]}px;width:${w[i]}px;top:${base - h}px;height:${h}px;${fill && `background:${fill}`}"></div>
        <p class="tall ${tone}" style="left:${x[i]}px;top:${base - h - 164}px;font-size:${it.n > 999 ? 116 : 172}px">${it.n.toLocaleString('en-US')}<small>${esc(s.unit)}</small></p>
        <p class="name" style="left:${x[i]}px;width:${w[i]}px;top:${base + 12}px">${em(it.name)}</p>`;
    }).join('');
    const room = base - s.items[1 - big].n * step - 164 - 72 - 40;
    return `${cols}${head(s, `left:${big === 0 ? 604 : 72}px;top:72px;width:${big === 0 ? 416 : 450}px;height:${Math.min(room, 640)}px`, 124, 76)}`;
  },

  // The real thing (log, code, message), big, with the telling part ringed the way a person would ring it.
  evidence(s) {
    need(s, ['headline', 'lines', 'ring', 'label']);
    if (!s.sample && !s.source) throw new Error('shape "evidence" needs "source" (where it came from) or "sample": true');
    return `<div class="sheet"><p class="label">${esc(s.label)}${s.sample ? ', sample' : ''}</p>${typed(s, s.lines.length > 6 ? 44 : 72, 38)}</div>
      <h1 class="fit flow under" data-headline data-max="150" data-min="92" style="max-height:290px">${em(s.headline)}</h1>`;
  },

  // The belief, corrected in place like an edit on a proof.
  strike(s) {
    need(s, ['before', 'cut', 'put']);
    const words = [s.before, s.cut, s.after].filter(Boolean).flatMap((t) => t.split(' '));
    const rows = 1 + (s.before ? 1 : 0) + (s.after ? 1 : 0) + 1;
    const line = (t, cls = '') => `<span class="${cls}">${esc(t)}</span>`;
    const longest = Math.max(...[s.before, s.cut, s.put, s.after].filter(Boolean).map((t) => t.length));
    const max = Math.min(280, Math.floor(860 / rows), Math.floor(936 / (longest * 0.5)));
    return `<div class="edit" style="height:${s.foot ? 980 : 1090}px"><h1 class="fit flow strike" data-headline data-say="${esc([s.before, s.put, s.after].filter(Boolean).join(' '))}"
        data-max="${max}" data-min="110" data-rows="${rows}" data-words="${words.length + 1}" style="max-height:900px">
        ${line(s.before)}<span class="cut">${esc(s.cut)}<svg data-draw viewBox="0 0 100 20" preserveAspectRatio="none"><path d="M-1 12 C 22 7, 60 13, 101 6"/></svg></span>
        ${line(s.put, 'put')}${s.after ? line(s.after) : ''}</h1>
      ${s.why ? `<p class="why">${em(s.why)}</p>` : ''}</div>`;
  },

  // A path through named steps, with the one that loops or breaks drawn as what it does.
  route(s) {
    need(s, ['headline', 'steps', 'turn']);
    const top = 430;
    const bottom = s.foot ? 1050 : 1150;
    const gap = (bottom - top) / (s.steps.length - 1);
    const x = 104;
    const y = (i) => top + i * gap;
    const t = s.turn;
    let draw = '';
    if (t.kind === 'loop') {
      const n = Math.min(t.times, 400);
      const x1 = x + 96, x2 = 900, r = Math.min(gap * 0.36, 86);
      // one turn of wire per run
      let d = `M${x} ${y(t.at)}`;
      for (let i = 0; i <= n * 16; i++) {
        const a = (i / 16) * 2 * Math.PI;
        d += `L${(x1 + (i / (n * 16)) * (x2 - x1) + Math.sin(a) * 34).toFixed(1)} ${(y(t.at) + 0 - Math.cos(a) * r).toFixed(1)}`;
      }
      draw = `<path class="coil" d="${d}"/>`;
      draw += `<path class="line" d="M${x} ${y(0)}V${y(s.steps.length - 1)}"/>`;
    } else if (t.kind === 'break') {
      draw = `<path class="line" d="M${x} ${y(0)}V${y(t.at) - 64}"/><path class="line gone" d="M${x} ${y(t.at) + 64}V${y(s.steps.length - 1)}"/>
        <path class="snap" d="M${x - 40} ${y(t.at) - 40}L${x + 40} ${y(t.at) + 40}M${x + 40} ${y(t.at) - 40}L${x - 40} ${y(t.at) + 40}"/>`;
    } else throw new Error('shape "route": turn.kind is "loop" or "break"');
    const dots = s.steps.map((_, i) => (t.kind === 'break' && i === t.at ? '' : `<circle class="${i === t.at ? 'bad' : ''}" cx="${x}" cy="${y(i)}" r="24"/>`)).join('');
    const names = s.steps.map((st, i) => {
      const loop = t.kind === 'loop' && i === t.at;
      return `<div class="step" style="left:188px;width:820px;top:${loop ? y(i) + Math.min(gap * 0.36, 86) + 6 : y(i) - 34}px"><p class="${i === t.at ? 'bad' : ''}">${em(st)}</p></div>`;
    }).join('');
    return `${head(s, 'left:72px;top:64px;width:936px;height:270px', 140, 84)}
      <svg data-draw class="over" width="${W}" height="${H}">${draw}${dots}</svg>${names}`;
  },

  // A collection. The things themselves are the picture, so give each a short key.
  index(s) {
    need(s, ['headline', 'items']);
    if (s.items.length < 3 || s.items.length > 7) throw new Error('shape "index" lists 3 to 7 items');
    const h = (s.foot ? 760 : 850) / s.items.length;
    const longest = Math.max(...s.items.map((i) => i.key.length));
    const size = Math.min(h * 0.96, 420 / (longest * 0.6));
    return `${head(s, 'left:72px;top:64px;width:936px;height:220px', 104, 76)}
      <ul class="index" style="top:310px;grid-auto-rows:${h}px;grid-template-columns:${Math.ceil(longest * size * 0.62 + 36)}px 1fr">
      ${s.items.map((i) => `<li><b style="font-size:${size.toFixed(1)}px">${esc(i.key)}</b><span>${em(i.name)}</span></li>`).join('')}</ul>`;
  },

  // Inside a carousel only: one thing taught. A key, a claim, a few plain words, and the thing itself.
  point(s) {
    need(s, ['headline', 'body']);
    const panels = (s.panels || []).map((p) => `<figure class="panel ${p.tone || ''}">
      ${p.label ? `<figcaption>${em(p.label)}</figcaption>` : ''}${typed(p, 58, 36)}</figure>`).join('');
    return `<div class="point">${s.key ? `<p class="giant">${esc(s.key)}</p>` : ''}
      <h1 class="fit flow" data-headline data-max="${s.key ? 92 : 132}" data-min="68" style="max-height:${s.key ? 200 : 300}px">${em(s.headline)}</h1>
      <p class="body">${em(s.body)}</p><div class="panels">${panels}</div></div>`;
  },

  // The last slide: he asks, from the bubble.
  close(s) {
    need(s, ['headline', 'save']);
    return `<div class="bubble"><h1 class="fit flow" data-headline data-max="112" data-min="68" style="max-height:500px">${esc(s.headline)}</h1>
        <svg data-draw width="150" height="96" viewBox="0 0 150 96"><path d="M0 0H130L20 96Z"/></svg></div>
      <img data-ink class="mark" src="${logo('teachmebro-mark.png')}" alt="">
      <div class="last"><p>${em(s.save)}</p><p class="follow">Follow <b class="key">${HANDLE}</b></p></div>`;
  },
};

export const names = Object.keys(SHAPES);
export const INSIDE_ONLY = ['point', 'close'];

// slides: shape objects in order. mode: "image" (one picture) or "carousel".
export function page(slides, mode) {
  const n = slides.length;
  const html = slides.map((s, i) => {
    if (!SHAPES[s.shape]) throw new Error(`unknown shape "${s.shape}". Shapes: ${names.join(', ')}`);
    const first = mode !== 'carousel' || i === 0;
    const last = mode === 'carousel' && i === n - 1;
    const surface = first || last || i % 2 === 0 ? 'tint' : 'white';
    const foot = first
      ? `<div class="who"><p class="handle">${HANDLE}</p><p>Altaf Shaikh${mode === 'carousel' ? ` <span class="n">1 / ${n}</span>` : ''}</p></div>
         <img data-ink class="wordmark" src="${logo('teachmebro-logo-wordmark.webp')}" alt="">`
      : `<div class="foot"><p>Altaf Shaikh <b class="handle">${HANDLE}</b></p><p class="n">${i + 1} / ${n}</p></div>`;
    return `<section class="slide ${surface} is-${s.shape}" data-shape="${s.shape}" data-first="${first}">${SHAPES[s.shape]({ ...s, foot: first })}<svg data-draw class="over pen" width="${W}" height="${H}"></svg>${foot}</section>`;
  }).join('\n');
  return `<!doctype html><meta charset="utf-8"><title>LinkedIn post</title>
<link rel="stylesheet" href="${pathToFileURL(join(here, 'look.css')).href}"><body>${html}
<script src="${pathToFileURL(join(here, 'in-page.js')).href}"></script>`;
}
