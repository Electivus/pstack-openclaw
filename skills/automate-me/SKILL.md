---
name: automate-me
description: "Use for \"automate me\", \"create/update/refresh my -mode skill\", \"turn/capture my preferences or working style into a skill\", or wanting agents to follow how the user works. Drafts or revises a personal -mode skill via OpenClaw skill authoring and unslop, optionally pulling fresh evidence from recent transcripts."
disable-model-invocation: true
---

# Automate me

Read the [OpenClaw runtime contract](../poteto-mode/references/openclaw.md) before running.

Find an existing personal mode with skills_search and skill_workshop list; read it before revising. Preserve preferences not superseded by the user.

Scope history to the requested workspace and time (on refresh, since the last revision). Use sessions_list, scoped sessions_search and anchored sessions_history, not raw transcript files. Compare corrections across multiple conversations: response style, delegation, verification, prose, git workflow and when to use particular skills. Do not export private examples or mistake one task’s constraints for standing preferences.

Ask focused questions about unresolved choices. Cluster only supported conventions. Draft a short imperative rule for each; apply unslop. Name the skill <handle>-mode and target its description to explicit requests to use that style. Default to manual invocation unless requested otherwise.

Show the proposed skill or diff. For a learned skill use skill_workshop draft for review, then create or patch the approved content. Edit user-owned workspace or repository skills directly at their existing destination. Verify the resulting frontmatter and rules against the requested style. Do not publish without authorization.
