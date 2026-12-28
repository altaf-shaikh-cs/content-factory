// The first-glance gate. Takes what in-page.js measured and returns what stops the post and what to look at.
// Sizes are canvas pixels; a phone shows the 1080 canvas at about 360, so divide by 3.
export const PHONE = 360;
export const LIMITS = {
  headlineFirst: 76, headlineInside: 60, readingFirst: 32, readingInside: 32, artefactFirst: 38, artefactInside: 33, signature: 32,
  headlineWords: 9, wordsFirst: 24, wordsFirstList: 40, wordsInside: 50, artefactLines: 12,
  lead: 1.8, contrast: 4.5, margin: 40, emptyBand: 360, slidesMin: 3, slidesMax: 12,
};

const words = (s) => s.split(/\s+/).filter((w) => /[\p{L}\p{N}]/u.test(w));
const plain = (s) => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '');
const numbers = (s) => (s.match(/\d[\d,.]*/g) || []).map((n) => n.replace(/[,.]+$/, '').replace(/,/g, ''));

// How much of a text can be found in what was read back from the phone-size picture, word by word.
export function readBack(want, got) {
  const b = plain(got);
  let total = 0, kept = 0;
  for (const word of words(want).map(plain)) {
    let row = Array(b.length + 1).fill(0); // the word may start anywhere
    for (let i = 1; i <= word.length; i++) {
      const next = [i];
      for (let j = 1; j <= b.length; j++) next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (word[i - 1] === b[j - 1] ? 0 : 1));
      row = next;
    }
    total += word.length; kept += word.length - Math.min(...row);
  }
  return total ? kept / total : 1;
}

export const readable = (headline, got) => readBack(headline, got) >= 0.85 && readBack('teachmebro', got) >= 0.7;

export function judge(built, { mode, post, phoneText, slides }) {
  const stop = [];
  const look = [];
  const L = LIMITS;
  if (built.fonts.length) stop.push(`fonts not installed here: ${built.fonts.join(', ')} (the look would silently change)`);
  const postNumbers = new Set(numbers(post));

  built.slides.forEach((s, i) => {
    const at = `slide ${i + 1}`;
    const size = (t) => `${Math.round(t.size)}px, ${(t.size / 3).toFixed(0)}px on a phone`;
    const cut = (t) => `"${t.text.slice(0, 40)}"`;
    if (s.broken) stop.push(`${at}: a picture did not load`);
    if (s.headlines !== 1) stop.push(`${at}: ${s.headlines} headlines; one idea means one`);
    if (s.nofit) stop.push(`${at}: the headline does not fit at a readable size. Shorten "${s.headline}"`);
    if (!s.handle) stop.push(`${at}: the handle is missing`);
    if (s.headlineSize < (s.first ? L.headlineFirst : L.headlineInside)) stop.push(`${at}: headline is only ${Math.round(s.headlineSize)}px`);

    const seen = new Set();
    for (const t of s.texts) {
      const say = (kind, msg) => { const k = `${kind}${t.text}`; if (!seen.has(k)) { seen.add(k); stop.push(`${at}: ${msg}`); } };
      const floor = t.role === 'headline' ? 0 : L[t.role + (t.role === 'signature' ? '' : s.first ? 'First' : 'Inside')];
      if (t.size < floor) say('size', `text too small (${size(t)}): ${cut(t)}`);
      if (t.contrast < L.contrast) say('contrast', `contrast ${t.contrast.toFixed(1)} is under ${L.contrast}: ${cut(t)}`);
      if (t.l < L.margin || t.r > 1080 - L.margin || t.t < L.margin || t.b > 1350 - 24) say('edge', `cut off or touching the edge: ${cut(t)}`);
      for (const k of s.inks) {
        if (Math.min(t.r, k.r) - Math.max(t.l, k.l) > 4 && Math.min(t.b, k.b) - Math.max(t.t, k.t) > 4) say('ink', `text runs into the drawing or logo: ${cut(t)}`);
      }
    }
    for (let a = 0; a < s.texts.length; a++) for (let b = a + 1; b < s.texts.length; b++) {
      const p = s.texts[a], q = s.texts[b];
      // neighbours need air between them; words inside one block do not
      const air = p.block === q.block ? 4 : -16;
      if (Math.min(p.r, q.r) - Math.max(p.l, q.l) > air && Math.min(p.b, q.b) - Math.max(p.t, q.t) > 4) stop.push(`${at}: text runs into text: ${cut(p)} and ${cut(q)}`);
    }

    const said = `${s.headline} ${s.reading}`;
    const count = words(said).length;
    const limit = s.first ? (s.shape === 'index' ? L.wordsFirstList : L.wordsFirst) : L.wordsInside;
    if (count > limit) stop.push(`${at}: ${count} words, the most that reads at a glance is ${limit}`);
    if (s.first) {
      const h = words(s.headline).length;
      if (h > L.headlineWords) stop.push(`${at}: the headline has ${h} words; ${L.headlineWords} is the most for one idea`);
      const next = Math.max(0, ...s.texts.filter((t) => t.role === 'reading' && !/\d/.test(t.text)).map((t) => t.size));
      if (s.shape !== 'index' && next && s.headlineSize / next < L.lead) stop.push(`${at}: two things compete; the headline must be ${L.lead}x the next text`);
      if (!s.picture) stop.push(`${at}: nothing is drawn, it is only text`);
    }
    const lines = new Set(s.texts.filter((t) => t.role === 'artefact').map((t) => Math.round(t.t / 8))).size;
    if (lines > L.artefactLines) stop.push(`${at}: ${lines} lines of code or log; ${L.artefactLines} is the most`);
    for (const n of numbers(said)) if (!postNumbers.has(n)) stop.push(`${at}: the number ${n} is not in the post text`);
    if (/\u2014/.test(said)) stop.push(`${at}: em dash`);
    if (/\p{Extended_Pictographic}/u.test(said)) stop.push(`${at}: emoji`);

    // the tallest strip with nothing in it
    const spans = [...s.texts, ...s.inks, ...s.drawn].map((r) => [r.t, r.b]).sort((x, y) => x[0] - y[0]);
    let edge = 0, gap = 0;
    for (const [t, b] of spans) { gap = Math.max(gap, t - edge); edge = Math.max(edge, b); }
    if (gap > L.emptyBand) stop.push(`${at}: an empty band ${Math.round(gap)}px tall; say more, draw more or use another shape`);
  });

  if (mode === 'carousel') {
    const n = built.slides.length;
    if (n < L.slidesMin || n > L.slidesMax) stop.push(`${n} slides; keep it between ${L.slidesMin} and ${L.slidesMax}`);
    else if (n < 6) look.push(`${n} slides is short for a carousel; could one image say it?`);
    const run = slides.findIndex((s, i) => i > 1 && s.shape === slides[i - 1].shape && s.shape === slides[i - 2].shape && !s.key);
    if (run > 0) look.push(`slides ${run - 1} to ${run + 1} are the same shape in a row`);
  }
  let phone = 'not checked on this machine (needs macOS)';
  if (phoneText !== null) {
    const got = readBack(built.slides[0].headline, phoneText);
    phone = `${Math.round(got * 100)}% of the headline read back from a ${PHONE}px picture`;
    if (got < 0.85) stop.push(`slide 1: at phone size only ${Math.round(got * 100)}% of the headline can be read`);
    if (readBack('teachmebro', phoneText) < 0.7) stop.push('slide 1: the handle cannot be read at phone size');
  }
  return { stop: [...new Set(stop)], look, phone };
}

export const ONLY_YOU = [
  'Is this the right picture for the idea, or just a tidy one?',
  'Would it stop you while scrolling?',
  'Does it look like you, and unlike your last three posts?',
  'Are the facts, the code and the numbers true?',
  'Is slide 2 worth the swipe? (carousel)',
];
