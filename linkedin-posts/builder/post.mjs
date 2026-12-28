#!/usr/bin/env node
// The LinkedIn post builder. A folder holds the finished text (final-post.md or post.md) and content.json.
//   node linkedin-posts/builder/post.mjs recommend <folder>
//   node linkedin-posts/builder/post.mjs covers <folder>                          every candidate first slide, side by side at phone size
//   node linkedin-posts/builder/post.mjs build <folder> [--as image|carousel] [--cover <shape>]
// Writes to <folder>/exports/build-N/, never over an older build. Upload files appear only when the check passes.
// Exit: 0 passed, 1 refused, 2 wrong command or content, 3 NOT BUILT because this machine lacks Chrome or a font.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { NotBuilt, openChrome } from './chrome.mjs';
import { ONLY_YOU, PHONE, judge, readBack, readable } from './check.mjs';
import { recommend } from './recommend.mjs';
import { H, INSIDE_ONLY, W, page } from './shapes.mjs';

const here = dirname(fileURLToPath(import.meta.url));

export function readFolder(folder) {
  const dir = resolve(folder);
  const file = ['final-post.md', 'post.md'].map((f) => join(dir, f)).find((p) => existsSync(p));
  if (!file) throw new Error(`No final-post.md or post.md in ${dir}`);
  const raw = readFileSync(file, 'utf8');
  // a finished post keeps its text under one of these two headings; post.md is the text itself
  const section = raw.split(/^## (?:Final Post|Caption \(carousel\))\s*$/m)[1];
  if (section === undefined && file.endsWith('final-post.md')) throw new Error(`${file} has no "## Final Post" or "## Caption (carousel)" section`);
  const post = (section ?? raw).split(/^## /m)[0].trim();
  const c = join(dir, 'content.json');
  return { dir, post, content: existsSync(c) ? JSON.parse(readFileSync(c, 'utf8')) : {} };
}

// What a machine reads in a picture the size a phone shows it. null when this machine cannot do it.
// The quick reader is harsh and sometimes misses clear type, so the careful one gets a second look before a refusal.
// The careful one takes most of a minute the first time ever, then well under a second.
function readPhone(png, headline) {
  if (process.platform !== 'darwin') return null;
  const src = join(here, 'read-phone.swift');
  const bin = join(tmpdir(), `read-phone-${createHash('sha1').update(readFileSync(src)).digest('hex').slice(0, 10)}`);
  try {
    if (!existsSync(bin)) execFileSync('swiftc', ['-O', src, '-o', bin], { stdio: 'ignore' });
    const quick = execFileSync(bin, ['fast', png], { encoding: 'utf8', timeout: 60000 });
    if (readable(headline, quick)) return quick;
    const careful = execFileSync(bin, ['accurate', png], { encoding: 'utf8', timeout: 90000 });
    return readBack(headline, careful) > readBack(headline, quick) ? careful : quick;
  } catch { return null; }
}

function nextBuild(dir) {
  const root = join(dir, 'exports');
  mkdirSync(root, { recursive: true });
  const n = Math.max(0, ...readdirSync(root).map((f) => Number(f.match(/^build-(\d+)$/)?.[1] || 0))) + 1;
  const out = join(root, `build-${n}`);
  mkdirSync(out);
  return out;
}

const clip = (i) => ({ x: 0, y: i * H, width: W, height: H });

async function render(chrome, slides, mode, { post, content }, out, name) {
  const html = join(out, `${name}.html`);
  writeFileSync(html, page(slides, mode));
  await chrome.load(pathToFileURL(html).href, W, H * slides.length);
  const built = await chrome.run('window.built');
  // a stand-in font changes every width, so nothing measured or drawn here would be the real slide
  if (built.fonts.length) throw new NotBuilt(`fonts not installed: ${built.fonts.join(', ')}`);
  const files = [];
  for (let i = 0; i < slides.length; i++) {
    const f = join(out, mode === 'carousel' ? `${name}-${String(i + 1).padStart(2, '0')}.png` : `${name}.png`);
    writeFileSync(f, await chrome.png(clip(i)));
    files.push(f);
  }
  const phone = join(out, `${name}-phone.png`);
  writeFileSync(phone, await chrome.png(clip(0), PHONE / W));
  const verdict = judge(built, { mode, post, facts: content.facts, phoneText: readPhone(phone, built.slides[0].headline), slides });
  const pdf = mode === 'carousel' && !verdict.stop.length ? await chrome.pdf() : null;
  rmSync(html); rmSync(phone);
  return { verdict, files, pdf };
}

// Several pictures at the width a phone shows them.
async function sheet(chrome, files, out, cols) {
  const html = join(out, 'sheet.html');
  const rows = Math.ceil(files.length / cols);
  const w = cols * (PHONE + 24) + 24, h = rows * (PHONE * 1.25 + 24) + 24;
  writeFileSync(html, `<meta charset="utf-8"><style>body{margin:24px;background:#D9D7DE;display:grid;grid-template-columns:repeat(${cols},${PHONE}px);gap:24px}img{width:${PHONE}px;display:block}</style>${
    files.map((f) => `<img src="${pathToFileURL(f).href}">`).join('')}`);
  await chrome.load(pathToFileURL(html).href, w, h);
  const file = join(out, 'phone-size.png');
  writeFileSync(file, await chrome.png({ x: 0, y: 0, width: w, height: h }));
  rmSync(html);
  return file;
}

const list = (title, rows) => (rows.length ? `${title}\n${rows.map((r) => `  - ${r}`).join('\n')}\n` : '');

function printRecommendation(r) {
  console.log(`RECOMMEND  ${r.format}\nWhy        ${r.why}\nEvidence   ${r.evidence}\nChange if  ${r.flip}\nNext       ${r.next}\nYour call: add --as image or --as carousel to override.\n`);
}

function printVerdict(name, v) {
  console.log(`${v.stop.length ? 'REFUSED' : 'PASSED '}  ${name}  (${v.phone})`);
  process.stdout.write(list('  Fix:', v.stop) + list('  Look at:', v.look));
}

async function main([command, folder, ...rest]) {
  const usage = readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 6).map((l) => l.slice(3)).join('\n');
  if (!['recommend', 'covers', 'build'].includes(command) || !folder) { console.log(usage); return 2; }
  const opt = (name) => { const i = rest.indexOf(`--${name}`); return i < 0 ? null : rest[i + 1]; };
  const source = readFolder(folder);
  const { dir, post, content } = source;
  const advice = recommend(post, content);
  printRecommendation(advice);
  if (command === 'recommend') return 0;

  const covers = content.covers || [];
  if (!covers.length) throw new Error('content.json needs "covers": one to four candidate first slides');
  const wrong = covers.find((c) => INSIDE_ONLY.includes(c.shape));
  if (wrong) throw new Error(`"${wrong.shape}" is for inside slides, not a first slide`);
  const mode = command === 'covers' ? 'image' : opt('as') || advice.format;
  if (mode === 'video') { console.log('This builder does not make video. Use the workflow above, or --as image.'); return 0; }
  if (!['image', 'carousel'].includes(mode)) throw new Error('--as is image or carousel');
  const cover = opt('cover') ? covers.find((c) => c.shape === opt('cover')) : covers[0];
  if (!cover) throw new Error(`no "${opt('cover')}" cover in content.json; it has ${covers.map((c) => c.shape).join(', ')}`);
  if (mode === 'carousel' && !content.slides?.length) throw new Error('a carousel needs "slides" in content.json');

  const chrome = await openChrome();
  const out = nextBuild(dir);
  try {
    if (command === 'covers') {
      const files = [];
      let bad = 0;
      for (const [i, c] of covers.entries()) {
        const r = await render(chrome, [c], 'image', source, out, `cover-${i + 1}-${c.shape}`);
        printVerdict(`cover-${i + 1}-${c.shape}`, r.verdict);
        files.push(r.files[0]); bad += r.verdict.stop.length ? 1 : 0;
      }
      console.log(`\nSide by side at phone size: ${await sheet(chrome, files, out, files.length)}`);
      console.log(list('\nOnly you can judge:', ONLY_YOU));
      return bad ? 1 : 0;
    }
    const slides = mode === 'image' ? [cover] : [cover, ...content.slides];
    const r = await render(chrome, slides, mode, source, out, 'draft');
    printVerdict(mode === 'image' ? 'image' : `carousel, ${slides.length} slides`, r.verdict);
    console.log(`\nLook at it at phone size: ${await sheet(chrome, r.files, out, Math.min(4, slides.length))}`);
    if (!r.verdict.stop.length) {
      const title = (content.title || 'LinkedIn post').replace(/[/:\\]/g, ' ').trim();
      const file = join(out, mode === 'carousel' ? `${title}.pdf` : `${title}.png`);
      writeFileSync(file, mode === 'carousel' ? r.pdf : readFileSync(r.files[0]));
      console.log(`Upload this: ${file}`);
      if (mode === 'carousel') console.log(`LinkedIn asks for a document title. Type: ${title}`);
    } else console.log('No upload file was made. Fix the lines above and build again.');
    console.log(list('\nOnly you can judge:', ONLY_YOU));
    return r.verdict.stop.length ? 1 : 0;
  } catch (e) {
    if (e instanceof NotBuilt) rmSync(out, { recursive: true, force: true });
    throw e;
  } finally { await chrome.close(); }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).then((c) => { process.exitCode = c; }, (e) => {
    if (e instanceof NotBuilt) console.error(`NOT BUILT  ${e.message}\nKeep the text and content.json. Build on a machine that has them.`);
    else console.error(`Error: ${e.message}`);
    process.exitCode = e instanceof NotBuilt ? 3 : 2;
  });
}
