# The Person's Own Scope

Read this reference when a session needs what the person it works for has said about themselves or their machine (which model each role runs on, what may be spent, how a session is started here, what this machine is known to do, a lesson about the machine or the person), and when it has learned such a fact. It is the one place that names where these are kept.

## The place

- What is true of the person a session works for, or of their machine, and of nobody else who works on a repository, is kept with that person and never in a repository: in the folder `~/.coding-agent-harness/`, where `~` is the person's home directory (on Windows, `%USERPROFILE%`). A session of any runtime finds it by this path, with nobody pointing it there, and reads it with its own file tools.
- What goes there is decided by whose fact it is: it holds for the person in another repository of theirs, and is not true for everyone who clones this one. The test is the same whether a repository is one person's alone or shared.

## Two parts, kept apart

The folder holds two files, one tied to the person and one tied to the machine. The test between them is whether a fact would still hold for the person at another machine.

- `person.md`, tied to the person:
  - the models the person has, and for each, what kinds of ask it is suited to and why, and what it needs passed to it;
  - for each role, the model it runs on at a setting (a setting as `model-routing.md`, The record of options, means it), and any fallback the person approved for it;
  - what the person may spend;
  - lessons about the person.
- `machine.md`, tied to the machine:
  - how a session is started, watched, reached and ended there, and how each model the person's part names is reached there (by which seat or relay);
  - what the machine is known to do, in the entry form `workspace-troubleshooting` (What this machine is known to do) gives;
  - lessons about the machine.

The person's part holds nothing of a machine, no seat, relay, path or tool, so it is right as it stands on another machine of theirs, copied there by hand. A fact of one repository on this machine (a seat named for it, an obstacle met only there) goes in the machine's part, its entry saying where it applies.

The record of models in the person's part and the record of sessions in the machine's part say what to do. What was observed or measured on the way to it is part of neither.

## Writing there

- A session that learns a fact of the machine, or a lesson about the machine or about the person, writes it into the part it belongs to without asking first, and tells the person in a line that it was written.
- What the person set stays theirs to change. Nothing a session writes there on its own account changes which model a role runs on or what may be spent.

## Granted

- A session reads and writes the place once the person has granted it in their own runtime settings, which reach every repository of theirs: in Claude Code, an entry for the folder in `permissions.additionalDirectories` of the user settings (`~/.claude/settings.json`); in Codex, a writable root for it (`sandbox_workspace_write.writable_roots` in `~/.codex/config.toml`); in GitHub Copilot, the person's remembered approval of the path.
- A session changes no permission setting itself. Where its access falls short, it tells the person what to add.

## When the place cannot be reached

A session that cannot reach the place, or finds no record of the person there, says so, and says what it therefore does not know: which model each role runs on, what may be spent, how a session is started there, what the machine is known to do, as far as the work needs each. It guesses nothing. It takes nobody else's record as the person's: a record of models or of sessions found in a repository's tracked files, or in another person's home, is not taken as theirs. It puts nothing that belongs in the place into a tracked file instead. Where the person is there to ask, it asks them for what the work cannot go on without.
