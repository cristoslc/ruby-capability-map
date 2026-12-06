# AGENTS.md

Adjunct to README.md. Read that first.

## Required preconditions after any `python3 scripts/gen.py`

1. **The generator must exit 0.** It calls `SystemExit` with `FAIL: anchor not found in shell: <label>`
   if the vendored shell has drifted. Never hand-edit `dist/capability-map.html` — fix `gen.py`
   and regenerate, or the next run silently reverts you.
2. **Verify the header/footer/books/legend patches landed.** The generator does one-shot regex
   replacement on the shell; a partial run leaves `tl-learning-plan` strings in the output.
3. **Re-validate URLs.** Only the URLs present in the regenerated `dist/capability-map.html`
   count, not the ones in earlier candidates. Extract from the DATA block and curl each one; the
   project norm is that all of them return 200.
4. **Run the render harness.** Syntax checking the script block is not enough — the card template
   is built by string interpolation and can emit `undefined` without a syntax error.

## Invariants worth knowing

- `shell/capability-map.html` is a **vendored** copy of `tl-learning-plan`'s shell, not a live
  reference. If you re-copy it from upstream, you must re-apply four things or the page regresses:
  the bridge box markup + `.bridge-box` CSS, the two badge styles, the two filter buttons, and the
  `Key texts` heading.
- The localStorage key must appear **twice** in the shell (getItem and setItem). The generator
  asserts this and replaces both. Replacing only one silently makes saves write to the sibling
  map's storage.
- Card `cls` values map to CSS `--c1`..`--c10` in the shell. Eight capabilities use `c1`..`c8`.
- The mermaid click-to-jump handler binds to node ids matching `/flowchart-C(\d+)-/`, so graph
  node ids **must** be `C1`..`C8` and must correspond to card `id` values.

## Deliberate non-goals

- No build step, no bundler, no npm. The page is a single HTML file by design.
- `dist/` and `docs/` are both generated output and must stay byte-identical. `diff -r dist docs`
  is the check. Never edit either by hand; never `cp` between them.
- No CI link-checking yet. If added, it should read the DATA block, not grep the markdown.
- Not a Rails course. Framework content belongs in `rails-capability-map`.
