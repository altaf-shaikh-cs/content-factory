// The storyboard review: Altaf approves the Reel beat by beat before anything renders in full
// (learnings-video-2f7qW3ICqIY item 1).
//   storyboard-v3.html  one still per beat at its key hit, rendered by the real composition through
//                       HyperFrames' own seek (`hyperframes snapshot`), the safe-zone bands drawn over it,
//                       a cue table (VO line, caption after holdOut, SFX with its time, key hit, time),
//                       and Approve / Reject / Notes per beat plus a cover row. Self-contained: open it
//                       straight from Finder.
//   review-v3.json      written next to the page: opened as a file, the first Save asks once where to
//                       put it (Chrome / Edge; pick this folder) and every change after that writes it
//                       again; served (--serve), every change POSTs it here. Notes also stay in the
//                       browser's localStorage, so nothing is lost before a save.
//   exports/timeline-sheet-v3.png  the whole timeline in one picture: beats, VO words, caption pages,
//                       key hits and SFX on a seconds ruler.
// Everything is read from the composition itself (window.REEL_TIMELINE, REEL_CUES, REEL_CAPTIONS,
// REEL_BANDS), so a re-voiced or re-timed reel rebuilds its storyboard with no edit here.
// usage: node storyboard-review.mjs            build the page, the stills and the sheet
//        node storyboard-review.mjs --serve    build, then serve it on http://127.0.0.1:4173 (PORT=...)
//                                              so Approve / Reject / Notes write review-v3.json directly
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import http from "node:http";
const require = createRequire("/Users/altaf.shaikh/Code-Space/AI/content-factory/agents/video-gen/renderer/package.json");
const { chromium } = require("playwright-core");

const DIR = path.dirname(new URL(import.meta.url).pathname);
const V = process.env.V || "v3";
const OUT = path.join(DIR, `storyboard-${V}.html`), REVIEW = path.join(DIR, `review-${V}.json`);
const SHOTS = path.join(DIR, "renders", `storyboard-${V}`);
const SHEET = path.join(DIR, "exports", `timeline-sheet-${V}.png`);
const serve = process.argv.includes("--serve");
const HF = fs.existsSync(`${process.env.HOME}/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes`)
  ? `${process.env.HOME}/.npm/_npx/702923228c2ce1e6/node_modules/.bin/hyperframes` : null;
const env = { ...process.env, DO_NOT_TRACK: "1", HYPERFRAMES_TELEMETRY: "0" };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const fmt = (t) => t.toFixed(2);

execFileSync("bash", [path.join(DIR, "prep.sh")], { stdio: "inherit" });

// 1. read the composition's own clock, cues and captions
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto("file://" + path.join(DIR, "index.html"));
await page.evaluate(() => document.fonts.ready);
const { tl, cues, caps, bands } = await page.evaluate(() => ({ tl: window.REEL_TIMELINE, cues: window.REEL_CUES, caps: window.REEL_CAPTIONS, bands: window.REEL_BANDS }));
// what v3 puts on screen, beat by beat, after the coverage rebuild (reel/coverage-v3.md: every carousel detail
// in its named beat). The frame: logo y 292-356, header y 380-444, visual y 470-1400, caption box y 1424-1512;
// no progress line. A beat that changes state has a "still" cue and shows a second still.
const onScreen = {
  h1: "CLAUDE IS / NOT A / CHAT BOX. slams in on the voice; the typing bubble below cracks just before the line ends",
  h3: "the title shrinks; six chips fly out of the bubble, each with a preview of its payoff (P3); BONUS lands in the dashed slot. Beside the title, the cover's details: 5 features + 1 bonus / to learn before / 2026 ends, the 2026 EDITION kicker on \"2026\", and a save for later cue. Chip 1 lights on \"ends\" and rises into the 01 header",
  "1a": "header 01 CLAUDE CODE; an Editor window is replaced on \"replaced\" by a Claude Code window, and on \"day\" the day's four jobs move into it: Learn a new repo. / Fix a failing test. / Plan first. / Ship it.",
  "1w": "your repo: four files and an agent tag; reads, edits, runs, checks light on their words while the agent moves to the file it works on",
  "1u": "three use cards on their verbs: Learn a new repo. / Ask how a request flows.; Plan first. / Shift+Tab: a plan, no edits. with the Shift + Tab keys pressed; Ship it. / Ask it to commit, then \"create a pr\" (lights on \"PR\")",
  "1b": "the real Claude Code screen (capture/claude-code-1b.ansi, not redrawn): the ask types in, the Enter key is pressed with a working pulse (P7), then a camera frames the run, the cart.js diff, and # pass 2 / # fail 0 on their verbs",
  "1s": "One window. My whole dev day. over one window with the Code tab. State A (first still): Start 1 desktop app, 2 Code tab, 3 open your repo folder, 4 type what you want, lit on the voice, and the past sessions in the sidebar (Fix signup test, Add rate limiter, Review open PRs, Draft release notes, Migrate config to YAML). State B: the eight panes side by side with their payoffs (Terminal, Browser, Diff lit on their words; Context, Model, Background tasks, Connectors, Past sessions after), then Arrange the panes side by side. One window gives you all of it.",
  "2a": "header 02 ARTIFACTS; the line on two white markers; a thing (a dashboard card) lights, the answer (a wall of text) is struck through",
  "2w": "a chat panel and the window Claude builds beside it; Something you can use, keep and share.; seven tiles, icon plus label: Diagram, Dashboard, Regex tester (on their words), JSON diff, Cron previewer, Page mock, then App that calls Claude",
  "2b": "State A (first still): the full ask pasted whole (Here's a CSV of 90 days of CI builds: date, branch, minutes, status. Make it a dashboard: build time trend, pass rate, slowest branches, filter by branch.), the CSV rows with a sample data tag, the send press (P7). State B: the artifact window: Artifact tag, Share, CI builds, last 90 days, Branch: all, Last 90 days, KPIs Builds / Pass rate / Median, Build minutes by week, Slowest branches, sample data; the filter lights on \"filter\", Share on \"share\"",
  "2g": "the artifact card: Private (lock) on \"private\", Share lights on \"Share\", calls Claude on \"calls\"; three viewers each fill their own plan meter; each viewer's own plan; the Gotcha line (the carousel's words) under it",
  "3a": "header 03 SCHEDULED TASKS · Preview; a prompt card gets a trigger and lifts into a cloud",
  "3w": "Three triggers: Schedule, API, GitHub fire on their words, each wiring into the prompt; the laptop closes on \"laptop\", closed on \"closed\", runs in the cloud; Recurring work runs with the laptop closed.",
  "3u": "four use cards with their triggers, on their verbs: Review PRs on a clock. / Every day at 9.; Triage new issues. / On each new issue.; Draft release notes. / On each release.; Run it from your pipeline. / One HTTP POST.",
  "3b": "the /schedule daily PR review at 9am ask is typed and sent (P7); Or click: claude.ai/code/routines > New task; ONE MORNING · every day: 08:00 laptop closed, the clock rolls to 09:00 on \"9\" and PR review runs, 09:30 on \"standup\" the laptop opens and the review is waiting. The clock lands in the header (P1, the running day starts)",
  "4a": "header 04 CONNECTORS; original art only: seven sockets around Claude light one per word; Claude lights on \"whole stack\" (no gauntlet, no stones)",
  "4w": "seven tools with their payoffs (GitHub PRs and commits, Jira creates, updates, moves tickets, Sentry reads the error, Slack reads the thread, Google Drive pulls the spec, Gmail finds the email, Descript edits the video); a power meter fills cell by cell to FULL STACK; No re-explaining context. / It keeps your tools in step.",
  "4b": "the clock rolls to 11:30; Fix the login-timeout ticket. is typed and sent (P7); the four-step chain lights on its verbs, each tagged with its tool (Moves the ticket to In Review · Jira last); the slim line Before: paste the ticket, open the PR, update Jira by hand. / After: one ask. (After lights on the send); the footnote Connect them once under Customize > Connectors. Set write tools to Needs approval.",
  "5a": "header 05 PLUGINS; one tool chip drops into Claude, then the kit lands and its five parts tick on \"skill set\"",
  "5w": "the kit holds five abilities with their payoffs, each landing on its name: Commands one word, whole workflow; Skills know-how on demand; Subagents specialists on call; Hooks runs every time; MCP servers tools come wired; all five tick on \"packed\"",
  "5b": "the kit is installed and copies onto three team seats; the seats ring on \"setup\"",
  "5t": "the clock rolls to 14:00; pr-review-toolkit, from the official marketplace. A kit of review agents, one install. (installed tick); the ask Review my changes before I open the PR. is typed and sent (P7); What Claude now does: the five checks tick on the voice, Hands you one list of issues to fix last; the slim Before / After line (After lights on \"list\"); Only install plugins you trust.",
  "6a": "the Subagents tile lifts out of where 5t's toolkit sat and becomes the BONUS header (P2); the two lanes wait at 30 % and light on \"subagents\"",
  "6w": "Something breaks mid-feature. / Hand it off, keep building. on white markers; seven interruption chips drop into the subagent lane, each with a hand-off arrow (Token expired, CI went red, Flaky test on their words; Review comment, Dependency alert, Doc lookup, On-call log check after); the lane lights on \"Hand it off\"; A background subagent takes the side task in its own context.; You keep your train of thought. It reports back when done.",
  "6b": "the clock rolls to 16:30; you keep building the checkout feature in the top lane; CI went red: auth token expired. drops in; the ask Use a subagent to handle this in the background. I'm staying on the feature. is typed and sent (P7); the CI card slides into the subagent lane",
  "6c": "the ask folds away; the subagent lane rises with its task and ticks reads the CI log, finds the expired token, renews it, reruns the tests, Reports back: done. on their verbs; Before: stop, fix, lose the thread. / After: keep building. (After lights on \"reports\")",
  o1: "the payoff dims to 30 %; THAT'S THE LIST lands on \"That's\"; the Save tile pops over it and the bookmark fills (P5)",
  o2: "Save steps aside; the Send tile pops beside it (P5)",
  o3: "the follow card: the mark, Follow @teachmebro for more AI content, and a Follow button pressed after the line (a small dip, then Following ✓); the mark settles with one soft ring; in the last 0.45 s the hook bubble rises into its frame-0 pose, so the loop restarts",
};
const SKIPWHY = { h1: "none: the title types in on the voice's words", "2a": "none: the marker line carries the words", "6a": "none: the bonus header carries the words", o3: "none: the end card carries the words" };
const HOLDWHY = { o1: "That's the list. is held out: the THAT'S THE LIST kicker carries it" };

// 2. one still per beat at its key hit (+0.25 s, the punch settled), through HyperFrames' own seek
const beats = tl.beats.map((b) => {
  const k = cues.find((c) => c.beat === b.id && c.kind === "key");
  const hit = k ? k.t : (b.vo_start + b.vo_end) / 2;
  const at = Math.round((k && k.still != null ? k.still : hit + 0.25) * 30) / 30;
  const extra = cues.filter((c) => c.beat === b.id && c.kind === "still").map((c) => ({ at: Math.round(c.t * 30) / 30, what: c.what }));
  return { ...b, hit, at, extra, keyWhat: k ? k.what : "", sfx: cues.filter((c) => c.beat === b.id && c.kind === "sfx"),
           marker: cues.find((c) => c.beat === b.id && c.kind === "marker"), caps: caps.filter((c) => c.beat === b.id) };
});
fs.rmSync(SHOTS, { recursive: true, force: true });
if (!HF) throw new Error("the cached hyperframes CLI is missing: npx --yes hyperframes@0.8.128 once, then re-run");
const shots = beats.flatMap((b) => b.extra.map((e) => e.at).concat([b.at]));
execFileSync(HF, ["snapshot", DIR, "--at", shots.map((t) => t.toFixed(3)).join(","), "--no-end", "--describe", "false", "-o", SHOTS], { env, stdio: ["ignore", "ignore", "inherit"] });
const frames = fs.readdirSync(SHOTS).filter((f) => /^frame-\d+-at-.*\.png$/.test(f)).sort();
if (frames.length !== shots.length) throw new Error(`snapshot wrote ${frames.length} frames for ${shots.length} stills`);
const jpg = (png) => {
  const j = png.replace(/\.png$/, ".jpg");
  execFileSync("magick", [png, "-resize", "540x", "-quality", "80", j]);
  return "data:image/jpeg;base64," + fs.readFileSync(j).toString("base64");
};
let fi = 0;
beats.forEach((b) => { b.imgs = b.extra.map((e) => ({ src: jpg(path.join(SHOTS, frames[fi++])), at: e.at, what: e.what })); b.imgs.push({ src: jpg(path.join(SHOTS, frames[fi++])), at: b.at, what: "key hit" }); });
const coverPng = path.join(SHOTS, "cover.png");
execFileSync("node", [path.join(DIR, "probe.mjs"), path.join(DIR, "cover.html"), "cover", "0"], { env: { ...env, SHOT: coverPng }, stdio: ["ignore", "ignore", "inherit"] });
const coverImg = jpg(coverPng);

// 3. the review page
const prior = fs.existsSync(REVIEW) ? JSON.parse(fs.readFileSync(REVIEW, "utf8")) : null;
const nSfx = cues.filter((c) => c.kind === "sfx").length, nKey = cues.filter((c) => c.kind === "key").length, nWords = tl.beats.reduce((n, b) => n + b.words.length, 0);
const bandBoxes = (b) => {
  const s = 1 / 3, box = (cls, x0, y0, x1, y1, label) => `<div class="bd ${cls}" style="left:${x0 * s}px;top:${y0 * s}px;width:${(x1 - x0) * s}px;height:${(y1 - y0) * s}px"><span>${label}</span></div>`;
  return box("ig", 0, 0, 1080, b.igTop[1], "Instagram top UI") + box("ig", 0, b.igBottom[0], 1080, 1920, "Instagram bottom UI") +
    box("ig rail", b.rail, b.igTop[1], 1080, b.igBottom[0], "rail") +
    box("zone", b.x0, b.logo[0], b.rail, b.logo[1], "logo") + box("zone", b.x0, b.header[0], b.rail, b.header[1], "header") +
    box("zone", b.x0, b.visual[0], b.rail, b.visual[1], "visual") + (b.line ? box("zone", b.x0, b.line[0], b.rail, b.line[1], "line") : "") +
    box("zone", 160, b.caption[0], 920, b.caption[1], "caption");
};
const row = (id, title, imgs, cells) => `
<section class="beat" data-id="${id}">
  <div class="stills">${imgs.map((im) => `<figure><div class="still"><img src="${im.src}" alt="${esc(title)} still at ${fmt(im.at)} s" width="360" height="640" />${bandBoxes(bands)}</div>${imgs.length > 1 ? `<figcaption>${fmt(im.at)} s · ${esc(im.what)}</figcaption>` : ""}</figure>`).join("")}</div>
  <div class="info">
    <h2>${esc(title)}</h2>
    <table>${cells.map(([k, v]) => `<tr><th>${k}</th><td>${v}</td></tr>`).join("")}</table>
    <div class="act">
      <button class="ok" data-v="approved">Approve</button><button class="no" data-v="rejected">Reject</button>
      <span class="state"></span>
    </div>
    <textarea placeholder="Notes for this beat"></textarea>
  </div>
</section>`;
const rows = [row("cover", "Cover (exports/cover-v3.png, the 3:4 grid and the Reels tab)", [{ src: coverImg, at: 0, what: "cover" }], [
  ["what", "logo at the top with the 2026 EDITION kicker beside it, the hook, the cracked bubble, 5 features + 1 bonus to learn before 2026 ends, the six chips with a preview of each payoff (P3), BONUS never 6"],
  ["safe box", "every word inside x 72-940, y 292-1512: inside the 3:4 grid crop and clear of the Reels overlay"],
])].concat(beats.map((b) => row(b.id, `${b.id === "h3" ? "h2" : b.id}  ·  ${fmt(b.start)} to ${fmt(b.end)} s  ·  ${b.imgs.length > 1 ? b.imgs.length + " stills" : "still at " + fmt(b.at) + " s"}`, b.imgs, [
  ["VO", esc(b.text)],
  ["caption", (b.caps.length ? b.caps.map((c) => `<span class="cap">${esc(c.text)}</span> <i>${fmt(c.t0)}-${fmt(c.t1)}</i>`).join("<br>") : `<i>${esc(SKIPWHY[b.id] || "none")}</i>`) + (HOLDWHY[b.id] ? `<br><i>${esc(HOLDWHY[b.id])}</i>` : "")],
  ["on screen", esc(onScreen[b.id] || "")],
  ["key hit", `${fmt(b.hit)} s · ${esc(b.keyWhat)}`],
  ["SFX", b.sfx.length ? b.sfx.map((c) => `<b>${esc(c.name)}</b> at ${fmt(c.t)} s, ${esc(c.what)}`).join("<br>") : "<i>none</i>"],
  ...(b.marker ? [["line", `${esc(b.marker.name)} lights at ${fmt(b.marker.t)} s`]] : []),
  ["time", `beat ${fmt(b.start)}-${fmt(b.end)} s · voice ${fmt(b.vo_start)}-${fmt(b.vo_end)} s · ${b.words.length} words`],
])));
const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Reel ${V} storyboard review</title>
<!-- generated by storyboard-review.mjs from index.html, cover.html and vo/timeline.json - do not edit -->
<style>
  :root { --bg: #14082e; --card: #1f0f45; --ink: #f4efff; --mute: #b7a6e8; --ok: #8be3a1; --no: #ff9a9a; --line: #3a2470; }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink); font: 15px/1.45 -apple-system, "Avenir Next", system-ui, sans-serif; }
  header { position: sticky; top: 0; z-index: 5; background: var(--bg); border-bottom: 1px solid var(--line); padding: 14px 24px; display: flex; flex-wrap: wrap; gap: 12px 22px; align-items: center; }
  header h1 { font-size: 19px; margin: 0 12px 0 0; }
  .stat { color: var(--mute); } .stat b { color: var(--ink); }
  header button, header label { font: inherit; }
  button { cursor: pointer; border-radius: 8px; border: 1px solid var(--line); background: var(--card); color: var(--ink); padding: 7px 14px; }
  button.primary { background: var(--ink); color: var(--bg); border-color: var(--ink); font-weight: 600; }
  #status { color: var(--mute); }
  main { padding: 18px 24px 80px; display: grid; gap: 18px; }
  .beat { display: grid; grid-template-columns: auto 1fr; gap: 22px; background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: 16px; }
  .beat.approved { border-color: var(--ok); } .beat.rejected { border-color: var(--no); }
  .still { position: relative; width: 360px; height: 640px; border-radius: 8px; overflow: hidden; }
  .still img { display: block; }
  .stills { display: flex; gap: 12px; align-items: flex-start; } figure { margin: 0; } figcaption { color: var(--mute); font-size: 13px; padding-top: 6px; max-width: 360px; }
  .bd { position: absolute; pointer-events: none; }
  .bd span { position: absolute; right: 3px; top: 1px; font-size: 10px; line-height: 12px; padding: 0 3px; border-radius: 3px; background: rgba(0,0,0,.55); color: #fff; white-space: nowrap; }
  .bd.ig { background: repeating-linear-gradient(45deg, rgba(255,80,80,.22) 0 6px, rgba(255,80,80,.08) 6px 12px); }
  .bd.zone { outline: 1px dashed rgba(255,255,255,.75); outline-offset: -1px; }
  body.nobands .bd { display: none; }
  .info h2 { font-size: 17px; margin: 0 0 10px; }
  table { border-collapse: collapse; width: 100%; }
  th { text-align: left; vertical-align: top; color: var(--mute); font-weight: 500; width: 92px; padding: 5px 10px 5px 0; }
  td { padding: 5px 0; border-top: 1px solid var(--line); }
  td i { color: var(--mute); font-style: normal; }
  .cap { background: #2E1065; padding: 1px 8px; border-radius: 5px; }
  .act { display: flex; gap: 10px; align-items: center; margin: 14px 0 8px; }
  .act .ok.on { background: var(--ok); color: var(--bg); } .act .no.on { background: var(--no); color: var(--bg); }
  .state { color: var(--mute); }
  textarea { width: 100%; min-height: 64px; border-radius: 8px; border: 1px solid var(--line); background: var(--bg); color: var(--ink); font: inherit; padding: 8px 10px; }
</style></head>
<body>
<header>
  <h1>Reel ${V} storyboard: approve before the full render</h1>
  <span class="stat"><b>${fmt(tl.total)} s</b> · ${tl.voice}</span>
  <span class="stat"><b>${tl.beats.length}</b> beats + cover</span>
  <span class="stat"><b>${nWords}</b> words</span>
  <span class="stat"><b>${nKey}</b> key hits</span>
  <span class="stat"><b>${nSfx}</b> SFX</span>
  <span class="stat" id="tally"></span>
  <label><input type="checkbox" id="bands" checked /> safe-zone bands</label>
  <button id="all">Approve all remaining</button>
  <button id="copy">Copy feedback</button>
  <button id="save" class="primary">Save review-${V}.json</button>
  <span id="status"></span>
</header>
<main>${rows.join("")}</main>
<script>
(function () {
  var KEY = "reel-review-${V}", PRIOR = ${JSON.stringify(prior)}, handle = null;
  var ids = Array.prototype.map.call(document.querySelectorAll(".beat"), function (s) { return s.getAttribute("data-id"); });
  var st = {};
  try { st = JSON.parse(localStorage.getItem(KEY) || "null") || (PRIOR && PRIOR.beats) || {}; } catch (e) { st = (PRIOR && PRIOR.beats) || {}; }
  if (st.beats) st = st.beats;
  function el(id) { return document.querySelector('.beat[data-id="' + id + '"]'); }
  function paint() {
    var a = 0, r = 0;
    ids.forEach(function (id) {
      var s = st[id] || {}, e = el(id);
      e.classList.toggle("approved", s.status === "approved"); e.classList.toggle("rejected", s.status === "rejected");
      e.querySelector(".ok").classList.toggle("on", s.status === "approved"); e.querySelector(".no").classList.toggle("on", s.status === "rejected");
      e.querySelector(".state").textContent = s.status ? s.status + (s.at ? " · " + s.at.slice(11, 16) + " UTC" : "") : "open";
      if (document.activeElement !== e.querySelector("textarea")) e.querySelector("textarea").value = s.notes || "";
      if (s.status === "approved") a++; if (s.status === "rejected") r++;
    });
    document.getElementById("tally").innerHTML = "<b>" + a + "</b> approved · <b>" + r + "</b> rejected · <b>" + (ids.length - a - r) + "</b> open";
  }
  function doc() {
    var beats = {}, a = 0, r = 0;
    ids.forEach(function (id) { var s = st[id] || {}; beats[id] = { status: s.status || "open", notes: s.notes || "", at: s.at || null }; if (s.status === "approved") a++; if (s.status === "rejected") r++; });
    return { reel: "${V}", composition: "index.html", timeline_total_s: ${tl.total}, saved_at: new Date().toISOString(),
             summary: { approved: a, rejected: r, open: ids.length - a - r, all_approved: a === ids.length }, beats: beats };
  }
  function status(t) { document.getElementById("status").textContent = t; }
  async function write(ask) {
    var json = JSON.stringify(doc(), null, 2) + "\\n";
    localStorage.setItem(KEY, JSON.stringify(st));
    if (/^https?:$/.test(location.protocol)) {
      var r = await fetch("review-${V}.json", { method: "POST", headers: { "content-type": "application/json" }, body: json });
      status(r.ok ? "saved review-${V}.json" : "save failed (" + r.status + ")"); return;
    }
    if (window.showSaveFilePicker) {
      try {
        if (!handle && ask) handle = await window.showSaveFilePicker({ suggestedName: "review-${V}.json", id: "reel-review", types: [{ description: "JSON", accept: { "application/json": [".json"] } }] });
        if (handle) { var w = await handle.createWritable(); await w.write(json); await w.close(); status("saved " + handle.name + " " + new Date().toLocaleTimeString()); return; }
        status("kept in this browser; Save writes review-${V}.json"); return;
      } catch (e) { if (e.name === "AbortError") { status("not saved"); return; } }
    }
    if (!ask) { status("kept in this browser; Save downloads review-${V}.json"); return; }
    var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([json], { type: "application/json" })); a.download = "review-${V}.json"; a.click();
    status("downloaded review-${V}.json: move it next to storyboard-${V}.html");
  }
  document.querySelector("main").addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-v]"); if (!b) return;
    var id = b.closest(".beat").getAttribute("data-id"), s = st[id] = st[id] || {};
    s.status = s.status === b.getAttribute("data-v") ? "" : b.getAttribute("data-v"); s.at = new Date().toISOString();
    paint(); write(false);
  });
  document.querySelector("main").addEventListener("input", function (ev) {
    if (ev.target.tagName !== "TEXTAREA") return;
    var id = ev.target.closest(".beat").getAttribute("data-id"), s = st[id] = st[id] || {};
    s.notes = ev.target.value; s.at = new Date().toISOString();
    clearTimeout(window.__t); window.__t = setTimeout(function () { paint(); write(false); }, 600);
  });
  document.getElementById("all").onclick = function () { ids.forEach(function (id) { var s = st[id] = st[id] || {}; if (!s.status) { s.status = "approved"; s.at = new Date().toISOString(); } }); paint(); write(false); };
  document.getElementById("save").onclick = function () { write(true); };
  document.getElementById("bands").onchange = function (e) { document.body.classList.toggle("nobands", !e.target.checked); };
  document.getElementById("copy").onclick = function () {
    var t = ids.map(function (id) { var s = st[id] || {}; return (s.status || s.notes) ? id + ": " + (s.status || "open") + (s.notes ? " - " + s.notes : "") : null; }).filter(Boolean).join("\\n");
    navigator.clipboard.writeText(t || "no feedback yet").then(function () { status("feedback copied"); });
  };
  paint();
})();
</script>
</body></html>
`;
fs.writeFileSync(OUT, html);
console.log(`storyboard: ${OUT} (${(html.length / 1024).toFixed(0)} KB, ${beats.length} beats + cover)`);

// 4. the timeline sheet: the whole reel in one picture
const PPS = 92, STRIP = 24, W = 60 + STRIP * PPS + 40, strips = Math.ceil(tl.total / STRIP);
const parts = [];
for (let s = 0; s < strips; s++) {
  const t0 = s * STRIP, t1 = Math.min(tl.total, t0 + STRIP), X = (t) => 60 + (t - t0) * PPS;
  const g = [];
  for (let t = Math.ceil(t0); t <= t1; t++) g.push(`<div class="tick" style="left:${X(t)}px"><span>${t}</span></div>`);
  for (const b of tl.beats) {
    if (b.end <= t0 || b.start >= t1) continue;
    const a = Math.max(b.start, t0), z = Math.min(b.end, t1);
    g.push(`<div class="beatbar ${b.label ? "lab" : ""}" style="left:${X(a)}px;width:${(z - a) * PPS - 2}px">${b.id === "h3" ? "h2" : b.id}</div>`);
    b.words.forEach((w, i) => { if (w.start >= t0 && w.start < t1) g.push(`<div class="word r${i % 3}" style="left:${X(w.start)}px">${esc(w.w)}</div>`); });
  }
  for (const c of caps) if (c.t1 > t0 && c.t0 < t1) { const a = Math.max(c.t0, t0), z = Math.min(c.t1, t1); g.push(`<div class="capbar" style="left:${X(a)}px;width:${Math.max(4, (z - a) * PPS - 2)}px">${esc(c.text)}</div>`); }
  for (const c of cues) if (c.t >= t0 && c.t < t1) {
    if (c.kind === "key") g.push(`<div class="pin key" style="left:${X(c.t)}px"><span>key ${fmt(c.t)}</span></div>`);
    if (c.kind === "sfx") g.push(`<div class="pin sfx" style="left:${X(c.t)}px"><span>${esc(c.name)} ${fmt(c.t)}</span></div>`);
    if (c.kind === "marker") g.push(`<div class="pin mk" style="left:${X(c.t)}px"><span>${esc(c.name)}</span></div>`);
  }
  parts.push(`<div class="strip"><div class="rl">${t0}-${Math.round(t1)} s</div>${g.join("")}</div>`);
}
const sheet = `<!doctype html><html><head><meta charset="utf-8"><style>
  body { margin: 0; background: #14082e; color: #f4efff; font: 13px/1.2 -apple-system, "Avenir Next", sans-serif; width: ${W}px; }
  h1 { font-size: 22px; margin: 0; padding: 18px 60px 4px; } p { margin: 0; padding: 0 60px 14px; color: #b7a6e8; }
  .strip { position: relative; height: 330px; border-top: 1px solid #3a2470; }
  .rl { position: absolute; left: 8px; top: 8px; color: #b7a6e8; }
  .tick { position: absolute; top: 28px; height: 290px; border-left: 1px solid #2a1858; } .tick span { position: absolute; top: -16px; left: -6px; color: #8f7cc8; font-size: 11px; }
  .beatbar { position: absolute; top: 40px; height: 34px; line-height: 34px; padding-left: 6px; background: #3D1A7A; border-radius: 5px; font-weight: 700; font-size: 15px; overflow: hidden; }
  .beatbar.lab { background: #7C3AED; }
  .capbar { position: absolute; top: 82px; height: 24px; line-height: 24px; padding: 0 5px; background: #2E1065; border: 1px solid #6527D6; border-radius: 4px; font-size: 12px; white-space: nowrap; overflow: hidden; }
  .word { position: absolute; padding-left: 3px; border-left: 2px solid #A27CF3; font-size: 13px; white-space: nowrap; }
  .word.r0 { top: 116px; } .word.r1 { top: 136px; } .word.r2 { top: 156px; }
  .pin { position: absolute; width: 0; } .pin span { position: absolute; left: 4px; white-space: nowrap; font-size: 12px; padding: 1px 5px; border-radius: 4px; }
  .pin::before { content: ""; position: absolute; left: -1px; width: 2px; }
  .pin.key { top: 186px; } .pin.key::before { height: 30px; background: #fff; } .pin.key span { top: 6px; background: #fff; color: #2E1065; font-weight: 700; }
  .pin.sfx { top: 226px; } .pin.sfx::before { height: 30px; background: #ffb86b; } .pin.sfx span { top: 6px; background: #ffb86b; color: #2a1300; }
  .pin.mk { top: 266px; } .pin.mk::before { height: 30px; background: #8be3a1; } .pin.mk span { top: 6px; background: #8be3a1; color: #08260f; }
</style></head><body>
<h1>Reel ${V} timeline: ${fmt(tl.total)} s, ${tl.beats.length} beats, ${tl.voice}</h1>
<p>Rows: beats (label beats bright) · caption pages after holdOut · VO words at their start · key hits (white) · SFX (amber). Read from index.html's REEL_CUES and REEL_CAPTIONS.</p>
${parts.join("")}
</body></html>`;
const sp = await browser.newPage({ viewport: { width: W, height: 400 } });
await sp.setContent(sheet);
await sp.screenshot({ path: SHEET, fullPage: true });
await browser.close();
console.log(`timeline sheet: ${SHEET}`);

if (serve) {
  const PORT = Number(process.env.PORT || 4173);
  http.createServer((req, res) => {
    const u = new URL(req.url, "http://127.0.0.1");
    if (req.method === "POST" && u.pathname === `/review-${V}.json`) {
      let body = "";
      req.on("data", (d) => { body += d; if (body.length > 1e6) req.destroy(); });
      req.on("end", () => {
        try { JSON.parse(body); fs.writeFileSync(REVIEW, body); res.writeHead(200).end("ok"); console.log(`saved ${REVIEW}`); }
        catch (e) { res.writeHead(400).end("not JSON"); }
      });
      return;
    }
    const f = u.pathname === "/" ? `storyboard-${V}.html` : u.pathname.slice(1);
    if (req.method === "GET" && (f === `storyboard-${V}.html` || f === `review-${V}.json`) && fs.existsSync(path.join(DIR, f))) {
      res.writeHead(200, { "content-type": f.endsWith(".json") ? "application/json" : "text/html; charset=utf-8" }).end(fs.readFileSync(path.join(DIR, f)));
      return;
    }
    res.writeHead(404).end();
  }).listen(PORT, "127.0.0.1", () => console.log(`serving http://127.0.0.1:${PORT}/storyboard-${V}.html; Approve / Reject / Notes write ${REVIEW}. Ctrl-C stops it.`));
}
