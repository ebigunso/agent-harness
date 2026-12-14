# Sessions In This Workspace

How a session is started, messaged, watched and ended in this workspace. Only a session that does one of these reads it: Counsel and the Orchestrator. As of 2026-12-15. What was seen, how often, and what was not tried is kept with the evidence, in `docs/coding-agent/sessions-evidence.md`; an instruction here says what to do, not how well it is supported.

- To start a session in a role for a dispatch, in any runtime Orca knows: `orca orchestration worker-start --agent <agent> --model <model> --effort <level>` with the work as its spec (the options are in the person's own scope, `~/.coding-agent-harness/`). Each start is a dispatch with its own id. Trial runs in Codex are not kept, as this workspace's own restriction.
- To give a session a further message:
  - One started through Orca: `orca orchestration send --to dispatch:<id>`, using its latest dispatch id. While it is open, the message is a follow-up in the same session; once it has been released, Orca reopens it with its context.
  - Any other session that works: over Orca's orchestration mail (`orca orchestration send`, `check`, `reply`), addressed to its Orca handle. The owner chose Orca on 2026-12-14; agmsg is no longer used for this.
- To watch a session started through Orca: `orca orchestration worker-show --dispatch <id>` for its state, `worker-read --dispatch <id>` for its output, `worker-list` for every one still holding a terminal.
- To release a session started through Orca once its work is settled: `orca orchestration worker-release --dispatch <id>`, which closes its terminal and keeps its transcript. The session that started it releases it.
- A Claude Code session started without Orca:
  - To start it in a role with a first message and without a person: use Claude Code's background option, naming the plugin's Orchestrator agent, with the message as its argument. Only in a folder the owner has trusted once in Claude Code; trust does not carry to a sibling folder or a new working tree, so where the work is in such a place, start the session in a trusted working tree and name the other repository to it by path. Only where the plugin is enabled.
  - To start it on a named model and at a named effort: give the same command its option naming the model and its option naming the effort level. Name both; a start that names neither runs on what the owner's settings give.
  - To see what it runs on: read the header of the runtime's log for it while it lives, or its transcript file, found by its full session id. Do not take it from the listing of sessions, which does not show it, nor from the session's own word.
  - To see whether it is alive, and working or waiting: read Claude Code's listing of sessions, which gives working, waiting with the kind of thing waited for, finished its turn, or stopped. Read what it waits for from what it last wrote. There is no means here to tell a session working long from one that is stuck.
  - To give it a further message once it has stopped: by the runtime's continuation, only once the session is gone from the listing, naming it by its full session id and giving no option beyond the message. Continuing a live session, a short id or an added option starts a copy. Read the printed note, count the relay as sent only when the original was woken, and end any copy.
  - A session that a started session starts does not get a plugin that was loaded for one session only.
  - To end it: use Claude Code's stop for that session. Leave removing an ended session from the runtime's list to the owner.
