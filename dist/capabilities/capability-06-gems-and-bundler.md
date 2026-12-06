# 6. Gems, Bundler, and the Shape of a Ruby Project

[Back to Capability Map](capability-map.html)

**The situation:** FileMaker ships a <code>.fmp12</code> and the platform is the unit of deployment. Python gave you virtualenv, pip, and requirements files; Node gave you package.json and node_modules. Ruby has a different shape: a <code>Gemfile</code> for your application's dependencies, a <code>.lock</code> file that is committed and authoritative, a <code>gemspec</code> for libraries, and a strong cultural norm that internal libraries are also gems. <code>bundle exec</code> exists for a reason that is genuinely non-obvious the first time, and pessimistic version constraints are a syntax you have to learn rather than guess.

**Coming from your background:** <strong>Transfers:</strong> requirements.txt / package.json instincts — pinning, lockfiles, and the difference between declared and resolved dependencies are the same idea. <strong>Doesn't transfer:</strong> the installation model. Ruby has no per-project <code>node_modules</code> by default; gems install globally and bundler constrains which versions your process loads at runtime. That is why <code>bundle exec</code> changes behaviour and why a second project can "break" the first only at the moment it runs — not at install time.

**What changes:** You can read a <code>Gemfile</code> and predict what <code>bundle install</code> will resolve, including <code>~&gt;</code> semantics, which surprise nearly everyone. You know why <code>bundle exec</code> exists and when omitting it produces a bug that cannot happen on a teammate's machine. You can scaffold a gem, know which four files matter, and reference it from another project by <code>path:</code> without publishing anything. You know what a binstub is for.

**You're ready when:** Given a <code>Gemfile.lock</code> you can trace a single gem's resolved version back to the constraint that allowed it. You can create a gem, use it locally via <code>path:</code>, then introduce a deliberate version conflict and read the resolver error until you can explain it without help. You can say what <code>bundle update</code> does that <code>bundle install</code> does not.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [Gemfile — the reference](https://bundler.io/guides/gemfile.html) — Bundler | Article | 30 min | Every directive, including <code>group</code>, <code>platforms</code>, and the <code>~&gt;</code> operator with worked examples. Read the pessimistic-constraint section twice; getting it wrong is a classic first-year Ruby mistake. |
| [RubyGems Guides](https://guides.rubygems.org/) — RubyGems team | Guide | ~2 hrs | The gem format itself: naming, versioning, executables, the gemspec, and how a gem is found. Read "Patterns" and "Gemspec" and skip the publishing walkthrough until you need it. |
| [Bundler — how it works](https://bundler.io/) — Bundler | Article | 45 min | The conceptual pages, especially on the lockfile and on <code>bundle exec</code>. This is the document that explains the thing you would otherwise cargo-cult for two years. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [RubyGems.org](https://www.rubygems.org/) — RubyGems community | Reference | varies | Read a gem's page properly once — downloads, dependencies, required Ruby version, source link, maintenance recency. Judging whether a gem is alive is a real skill and this is where you practise it. |
| [Ruby Toolbox](https://www.ruby-toolbox.com/) — Ruby Toolbox | Reference | varies | Category-by-category comparison with maintenance signals. Useful for "which of these five gems do people actually use" questions, and honest about the ones with no clear winner. |
| [Creating a gem](https://bundler.io/guides/creating_gem.html) — Bundler | Guide | 1 hr | The scaffold walkthrough, including the parts of <code>bundle gem</code> output that confuse everyone (why there is both a Gemfile and a gemspec in the same repo). |

### Practice This

Run <code>bundle gem</code> and build one real class with one real test. Reference it from a second project with <code>gem "thing", path: "../thing"</code>. Then pin a transitive dependency to an impossible version and read the resolver output carefully until the conflict report makes sense — this is the skill, not the scaffold. Finally run <code>bundle exec ruby -e "puts Gem.loaded_specs.keys"</code> and compare to what the Gemfile says.
