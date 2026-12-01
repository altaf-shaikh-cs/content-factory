# The one real Claude Code screen (beat 1b)

`claude-code-1b.ansi` is the terminal pane as Claude Code drew it, captured with
`tmux capture-pane -e`, not redrawn. It runs from the ask to the "Churned" line; the header (model,
plan, path) is cut, and the OSC 8 file links, which carried the local path, are stripped.

- Captured 2026-11-29, Claude Code v2.1.332, in a 96-column tmux pane.
- Repo: `demo-cart/` as it was before the fix (one failing test: `total` ignores `qty`).
- Command: `claude --setting-sources project,local --permission-mode acceptEdits --allowedTools 'Bash(npm test:*)' 'Bash(node --test:*)' Read Edit Glob Grep`,
  then the ask `Fix the failing test.` User settings are skipped so no plugin, hook or status-line
  text from this machine enters the frame.
- `claude-code-1b.png` is the pane rendered by `ansi2html.py` and headless Chrome at 2x
  (2320x2600). The composition may embed the HTML from `ansi2html.py` instead, for crisp text.

What the pane shows, in the order 1b speaks it: the ask, `Bash(... npm test ...)` (the run that
fails), `Update(cart.js)` with the one-line diff (the edit), `Bash(npm test ...)` with `# pass 2`,
`# fail 0` (the rerun). No company, user or internal tool name appears in it.
