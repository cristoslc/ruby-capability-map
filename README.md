# Ruby Capability Map

An accelerated Ruby course for an engineer who already programs — specifically one arriving
from **FileMaker**, with Python, TypeScript, JavaScript, and a little C# behind them.

Live site: **https://cristoslc.github.io/ruby-capability-map/capability-map.html**

Sister project of [tl-learning-plan](https://github.com/cristoslc/tl-learning-plan) and
[rails-capability-map](https://github.com/cristoslc/rails-capability-map) — same page design,
same interaction model, different domain. Those two cover *architecture thinking* and *the Rails
framework*. This one covers **the language**, and it assumes the reader is not a beginner
programmer.

## Why this shape

Most Ruby learning material is written for career changers. It spends weeks on what a variable
is, and never addresses the thing that actually blocks an experienced engineer: **Ruby's object
model is not the one you have.** Method resolution runs through singleton classes and mixed-in
modules; classes are open at runtime; a class definition is executable code, not a declaration.

So every capability here has an extra section the sibling maps don't have — **"Coming from your
background"** — that names what transfers from your existing languages and, more usefully, what
does not. The FileMaker background is treated as a real asset in places (data modelling,
relationship cardinality) and a real hazard in others (testing culture, value objects vs. hashes).

## The capabilities

| # | Capability | Focus |
|---|-----------|-------|
| 1 | Build the Object Model Mental Model | Method lookup, `include`/`extend`/`prepend`, `self` |
| 2 | Blocks, Procs, and the Implicit Protocol | `yield`, `&block`, proc vs. lambda, arity and `return` |
| 3 | Make Enumerable Your Working Vocabulary | `map`/`select`/`reduce`, `group_by`, `tally`, laziness |
| 4 | Duck Typing, Contracts, and Failing Loudly | Implicit protocols, RBS, Sorbet, when not to type-check |
| 5 | Objects That Earn Their Keep: Value Objects and Nil | `Data.define`, `Struct`, nil boundaries, POODR |
| 6 | Gems, Bundler, and the Shape of a Ruby Project | Gemfile, lockfiles, `bundle exec`, pessimistic constraints |
| 7 | Make Testing a Reflex, Not a Project | Minitest, RSpec, doubles, what a test would *not* catch |
| 8 | Read the Magic: Metaprogramming Literacy and Debugging | `method_missing`, DSLs, `debug`, backtraces |

Capability 1 is the gateway. 6 is deliberately early and independent — you need it to work on
anything real. 8 is last because it is much easier once 7 exists (you can only safely change code
you can check).

**This is not a Rails course.** Once these are solid, go to
[rails-capability-map](https://cristoslc.github.io/rails-capability-map/capability-map.html).

## How it's built

Single source of truth: `scripts/gen.py` holds every capability's text and resources, and generates:

Everything is written to **both** `dist/` and `docs/`, byte-identical:

- `capability-map.html` — the interactive map (filters, progress checkboxes, dark mode, clickable mermaid graph)
- `capabilities/*.md` — one plain-markdown source per capability
- `capability-graph.mmd` — the mermaid source
- `index.html` — redirect to the map

`docs/` exists because GitHub Pages on a user site only serves from `/` or `/docs`, and the repo
root is already doing other work. The generator writes both in one pass so they cannot drift —
never hand-copy between them.

```bash
python3 scripts/gen.py
```

The page shell lives in `shell/capability-map.html` — **vendored**, not referenced from a sibling
checkout, so this repo builds standalone. It is the tl-learning-plan shell with four deliberate
deltas:

1. a new per-card **"Coming from your background"** section (`.bridge-box`) that the upstream shell lacks
2. `exercise` and `reference` format badges, plus filter buttons for `guide` and `exercise`
3. `Key texts` replaces the O'Reilly-specific books heading
4. progress persists under `ruby-cap-progress`, separate from the sibling maps

The generator fails loudly if a patch anchor is missing or if the shell's localStorage key count
changes, rather than silently producing a half-branded page.

## Deploy

GitHub Pages, **branch source**: `main`, folder `/docs`. Any push to `main` redeploys.

There is also a `.github/workflows/pages.yml` in the repo that serves `dist/` via Actions. It is
inert unless Pages is switched to `build_type: workflow`; it was left in place because pushing a
workflow file requires a token with `workflow` scope. Either mode works, but pick one — running
both is confusing.

## Curation notes

- Every resource URL was validated (HTTP 200) at time of writing; 39 unique links.
- Deliberately thin on video courses. Avdi Grimm's Graceful.Dev "garden paths" are used because
  they are five-minute episodes, which suits a working engineer better than a 20-hour course.
- Deliberately heavy on **official core docs** (`docs.ruby-lang.org`). They are unusually good for
  Ruby and reading the method tables is the fastest route to fluency for someone who already
  programs.
- Current to **Ruby 4.0.x** (stable as of late 2026) and **Rails 8.x**.
- Honest about cost: *99 Bottles of OOP* and *Rebuilding Rails* are flagged as projects rather than
  reads, so they don't get started casually and abandoned.

## License

Content is provided as-is for reference and adaptation. External resources (books, talks,
articles) are the property of their respective authors.
