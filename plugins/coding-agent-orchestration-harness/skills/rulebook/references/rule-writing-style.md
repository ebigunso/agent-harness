# Rule Writing Style

Goal: a rule protects something its reader can name and reduces rework. A rule is text that binds and is written as `durable-docs-authoring` states: it says what it protects and why, and leaves the case it does not list to its reader, with no list of exceptions.

A rule file is built to what good design means by default, stated once for every kind of work in `engineering-quality-baselines/references/core-principles.md#good-design-by-default`.

Prefer:
- One sentence per rule, its reason included.
- Clear scope and trigger.
- A rule a reader can check was followed.
- Promote at the evidenced scope, not the broadest phrasing the incident could support.

Examples:

Good:
- “Before reporting done, run the CI checks mapped to the paths you touched: a failure found after the pull request opens costs a review round.”
- “Regenerate the lockfile with the package manager, never by hand: a hand edit passes review and breaks the next install.”

Bad:
- “Try to run tests when possible.” (no trigger, no reason)
- “Be careful with changes.” (nothing to check)
- “Never edit generated files, except the lockfile, the schema dump, or when the build is broken.” (a list of exceptions in place of the reason)

Deduplication:
- If a new rule overlaps an old rule, merge them rather than adding a near-duplicate.

Migration staging:
- If a rule is cross-repo and procedural, stage it in `docs/coding-agent/skill-candidates.md` or `docs/coding-agent/skill-drafts/*.md`.
- If it is repo-specific (commands, paths, CI mapping), keep it in normal sections.
