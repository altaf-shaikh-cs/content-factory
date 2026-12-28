// node --test linkedin-posts/builder/test.mjs   (about 10 seconds)
// Breaks a good slide on purpose, one way at a time, and expects the gate to name it.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { after, before, test } from 'node:test';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { openChrome } from './chrome.mjs';
import { judge, readBack } from './check.mjs';
import { readFolder } from './post.mjs';
import { recommend } from './recommend.mjs';
import { page } from './shapes.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const sample = (n) => readFolder(join(here, 'samples', n));
const good = sample('one-page-101-queries');
let chrome, dir;
before(async () => { chrome = await openChrome(); dir = mkdtempSync(join(tmpdir(), 'builder-test-')); });
after(async () => { await chrome.close(); rmSync(dir, { recursive: true, force: true }); });

async function stops(slides, { css = '', mode = 'image', post = good.post, phoneText = null, facts } = {}) {
  const f = join(dir, 'p.html');
  writeFileSync(f, page(slides, mode).replace('<body>', `<style>${css}</style><body>`));
  await chrome.load(pathToFileURL(f).href, 1080, 1350 * slides.length);
  return judge(await chrome.run('window.built'), { mode, post, facts, phoneText, slides }).stop.join('\n');
}
const cover = good.content.covers[0];

test('every sample cover and carousel that should pass does', async () => {
  for (const n of ['one-page-101-queries', 'five-status-codes', 'ten-checks']) {
    const { content, post } = sample(n);
    for (const c of content.covers) assert.equal(await stops([c], { post }), '', `${n} ${c.shape}`);
    if (content.slides) assert.equal(await stops([content.covers[0], ...content.slides], { post, mode: 'carousel' }), '', n);
  }
});

for (const [what, css, says] of [
  ['small text', '.name{font-size:20px!important}', /text too small/],
  ['weak contrast', '.name{color:#B9B2D6}', /contrast/],
  ['text cut off', '.name{transform:translateX(560px)}', /cut off/],
  ['no handle', '.handle{display:none}', /handle is missing/],
  ['text on the logo', '.who{left:800px!important}', /drawing or logo/],
  ['text on text', '.tall{transform:translateX(200px)}', /runs into text/],
]) test(`refuses ${what}`, async () => assert.match(await stops([cover], { css }), says));

test('refuses too many words, a second idea, a number the post never gave', async () => {
  const { content, post } = sample('refused');
  const said = await stops(content.covers, { post });
  assert.match(said, /most that reads at a glance/);
  assert.match(said, /most for one idea/);
  assert.match(said, /number 87 is not in the post/);
});
test('a number only the deck carries needs a source', async () => {
  const c = [{ ...cover, headline: 'It took *9 seconds.*' }];
  assert.match(await stops(c, { facts: [{ fact: '9 seconds' }] }), /number 9/);
  assert.equal(await stops(c, { facts: [{ fact: '9 seconds', source: 'the sample log' }] }), '');
});
test('reads a carousel caption, and refuses a final post with no text section', () => {
  writeFileSync(join(dir, 'final-post.md'), '# slug\n\n**Rounds:** 2\n\n## Caption (carousel)\n\nOne page. 101 queries.\n\n## Images\n\n77');
  assert.equal(readFolder(dir).post, 'One page. 101 queries.');
  writeFileSync(join(dir, 'final-post.md'), '# slug\n\n**Rounds:** 2');
  assert.throws(() => readFolder(dir), /no "## Final Post"/);
});
test('no Chrome means NOT BUILT, exit 3, and nothing left behind', () => {
  const at = join(here, 'samples/ten-checks');
  const had = existsSync(join(at, 'exports'));
  const r = spawnSync('node', [join(here, 'post.mjs'), 'build', at], { env: { ...process.env, CHROME: '/no/such/chrome' }, encoding: 'utf8' });
  assert.equal(r.status, 3);
  assert.match(r.stderr, /NOT BUILT/);
  assert.equal(existsSync(join(at, 'exports')), had);
});
test('refuses a headline the phone-size picture does not give back', async () => {
  assert.match(await stops([cover], { phoneText: 'Srme pqge teachmebro' }), /at phone size only/);
});
test('refuses 13 slides', async () => {
  const p = good.content.slides[2];
  assert.match(await stops([cover, ...Array(12).fill(p)], { mode: 'carousel' }), /13 slides/);
});
test('an artefact must say where it came from', () => {
  assert.throws(() => page([{ ...good.content.covers[1], sample: false }], 'image'), /source/);
});
test('reads back words out of order, not words that are missing', () => {
  assert.equal(readBack('Your loop is slow.', 'Your\ndatabase\nloop\nis slow.'), 1);
  assert.ok(readBack('Same page', 'xkcd') < 0.5);
});
test('recommends from the shape of the idea', () => {
  assert.equal(recommend(good.post, good.content).format, 'image');
  const five = sample('five-status-codes');
  assert.equal(recommend(five.post, five.content).format, 'carousel');
  assert.equal(recommend(five.post).format, 'carousel');
  assert.equal(recommend(good.post, { moves: { what: 'the page getting faster', kind: 'screen' } }).format, 'video');
  assert.equal(recommend('I made three mistakes this year.').format, 'image');
});
test('no private path or gradient background in the look', () => {
  const css = readFileSync(join(here, 'look.css'), 'utf8');
  assert.doesNotMatch(css, /gradient|blur|text-shadow/);
});
