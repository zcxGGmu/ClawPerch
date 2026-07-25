# Lessons

- When the user says the product interaction prototype needs more polish, treat the next step as design/spec refinement, not implementation scaffolding.
- Use Chinese for ClawPerch-facing prototype copy, design specs, and planning docs unless the user asks otherwise.
- For ClawPerch V4, prioritize the combined daily patrol monitoring and task queue management journeys over the blocked-intervention journey.
- Before sharing or reusing a Visual Companion URL, verify the server with a real GET request; if it has timed out, restart it and provide the new port.
- For ClawPerch Agent Fleet, prefer compact horizontal status rows over dense card grids when the design must scale to many OpenClaw-created Agents; use click/selection to reveal details.
- When referencing Mission Control, borrow control-plane information architecture patterns such as global command/search, task pipeline, activity stream, and governance gates; do not copy its code, assets, or product scope wholesale.
- For ClawPerch Agent Fleet, the default Agent list item must read as one compact horizontal bar; queue, cost, recent event, tool-call counts, and explanatory context belong in the expanded row or detail drawer.
- After each completed project phase, commit the finished changes with a detailed Chinese commit message so restarted Codex sessions preserve the same checkpointing habit without a reminder.
- After each stage-level checkpoint, automatically update `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and any handoff prompt/status file with completed items, unfinished items, verification evidence, the latest commit SHA, and the exact next action before ending the turn.
- When the user asks to preserve a working habit, record it immediately in `tasks/lessons.md`; for ClawPerch stage checkpoints, always update status docs and the next-startup prompt, include stable code checkpoint SHAs, note the previous status checkpoint when useful, and tell the next startup to confirm the newest status commit with `git log -1 --oneline`.
- For every ClawPerch stage-level task completion, do not wait for a separate reminder: update progress docs, record completed and unfinished scope, refresh `tasks/next-startup-prompt.md`, commit the status handoff in Chinese, and return a copyable next-startup prompt.
- When the user asks for the next-startup prompt after a checkpoint, return only the prompt text unless they explicitly ask for status, explanation, or verification details.
- Treat the user request to “update development status and provide next-startup prompt” as a standing checkpoint rule: after every completed stage-level task, update `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, and `tasks/lessons.md` when the habit itself changes; clearly list completed vs. not completed work; commit the handoff docs; then return a copyable prompt for the next Codex startup.
