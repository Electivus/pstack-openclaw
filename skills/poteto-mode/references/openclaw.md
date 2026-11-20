# Running pstack on OpenClaw

Use the tools exposed in the current session. Names here are logical tool names; a harness may namespace them. The run's tool policy and the user's requested outcome apply throughout. Activating a skill does not authorize messages, PRs, merges, schedules, or changes to settings.

## Delegate a verifiable unit

Do small or dependent work here. For a genuinely independent slice, give one owner the goal, scope, inputs, expected deliverable and verification. Use `sessions_spawn` (`runtime: "subagent"`, `visible: true`, `cleanup: "keep"`). These are supervised child sessions: the operator can see and steer them; they aren't public shares. Do **not** substitute a hidden helper, collector, ACP run or separate top-level session. If visible delegation is unavailable, continue what you can locally and say which independent check is missing.

Example: adapt the project ID and the task to the actual checkout. Omit `projectId` to inherit the parent workspace if appropriate.

```json
{
  "runtime": "subagent",
  "visible": true,
  "cleanup": "keep",
  "label": "Verify offline recovery",
  "projectId": "example-project",
  "task": "Check reconnect behavior in the existing offline fixture; do not edit. Return what you ran, the observed state after reconnect, and any untested branch."
}
```

- Use the **registered project ID**, not a guessed slug. A sidebar group is not a project. On an authorized host, `openclaw gateway call projects.list --json` lists projects. To register a requested existing checkout, use `projects.register` with its absolute path and optional name; the checkout needs a commit. Re-registration of the same checkout reuses the project.
- For concurrent writers use distinct managed worktrees (`worktree: true`, registered project and, if needed, `worktreeBaseRef` at the intended commit). Commit shared starting material first: a worktree does not inherit another checkout's uncommitted edits. For readers, share the exact commit or artifact to inspect. Branch/patch ownership, not visibility alone, makes writes independent.
- Use an inherited model unless a configured role or the request calls for an available override. Keep evidence independent; do not give a blind reviewer the implementation verdict.
- Keep the returned key/run ID; link the supplied session URL if provided, never synthesize a public one. Do other independent work. When waiting on announced children, yield to the completion event instead of polling. Inspect returned artifacts on the right head; a child reporting “done” is not proof. For a new work round use a fresh child with the original brief, later instructions and the prior branch and evidence. Resume the same child only when the work depends on state costly to transfer, such as a running process or uncommitted changes. Before retrying an uncertain spawn, reconcile its returned session or run ID.
- If the child lacks a parent-only tool (progress, scheduling, publication), have it return the evidence or request the scoped action. The parent performs only the authorized part. A failed placement or lost response isn't a reason to launch another writer blindly.

## Role selection

Use `agents_list` to check targets available to the caller. If the OpenClaw operator installed the [isolated profiles](../../../README.md#perfis-isolados), set `agentId: "poteto-agent"` for implementation and `agentId: "poteto-reviewer"` for read-only review or a cross-judge. Keep the chosen role's workspace separate from the code workspace; pass the project or reviewed artifact explicitly. Without a configured implementation profile, use the [worker brief](../../../agents/poteto-agent.md) in a visible child only if sharing the agent identity is acceptable. If identity isolation is required and no profile is available, report the limitation instead.

The session driving the playbook selects, launches and synthesizes independent review. At this installation that is the main agent. Launch a fresh visible reviewer with isolated context, the agreed brief and the exact diff, commit or artifact. The reviewer didn't write it and makes no changes. If the playbook calls for a panel, keep its independent seats and model diversity when available. If independent review is needed but the required visible isolated reviewer is unavailable, keep the verification gap explicit. Don't add a separate review for every task.

Use specialized briefs for narrower work, not extra identities. Comment Sicko proposes deletions or performs a scoped comment-only edit as the playbook directs. A worker that will write a patch uses the implementer, not the read-only reviewer.

## Progress, verification and publication

Keep substantial work visible with `progress_card`; make evidence readable through a concise report, not a dashboard per subtask. Use an existing project verification driver or run the real CLI, browser, paired node or desktop. For a web app, show the app's portal when available; a successful port probe is not proof of what the requesting viewer sees. Attach artifacts only to their intended audience. Use a widget when the operator needs to interact with a comparison or decision.

For GitHub, distinguish code changes, PR preparation, publication and landing. Use the repository's supported workflow and the current session's publication binding when applicable. Requested/publishing is not published; reconcile an uncertain request by its receipt, never a second push to compensate. A role brief cannot confer merge or force-push authority. For long waits prefer native completion notifications; when unattended monitoring needs a timer, scope a session-targeted automation to the authorized goal, retain its job ID and stop/rearm the same job until the stated terminal condition. Never claim a continuation was scheduled without its receipt.

## Learning without a second memory system

A hidden `:subagent:` session and a visible, retained child are **not** equivalent. In OpenClaw 2026.11.5, visible children use ordinary `:dashboard:` keys. These keys are not excluded by the background review filter. Review still depends on the host's learning mode, tool availability (`skill_workshop`), reported model, qualifying iterations and valid session evidence. Visibility enables supervision; it is not a promise that a new skill will be written.

Keep the reusable *method* with its successful check or correction in the child conversation. Let the child use Workshop when available and appropriate. Return the lesson and whether it was already saved; the parent checks for an existing change before considering another one. Use Workshop for learned skills: list, view the relevant entry, then patch it or create a focused skill for a distinct repeatable procedure. Respect the operator's learning/review preferences. Project-specific knowledge belongs in that repository, not global memory. Never export private transcripts, secrets or user data as examples. If no durable lesson emerged, no write is needed.

For recall, use scoped session search and bounded history; use memory search/get for recorded decisions when relevant. Do not open the raw transcript store. See OpenClaw's [self-learning](https://docs.openclaw.ai/tools/self-learning) and [subagent lifecycle](https://docs.openclaw.ai/tools/subagents) for host behavior.
