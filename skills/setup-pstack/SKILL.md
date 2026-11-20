---
name: setup-pstack
description: Configure which models pstack uses per role and at what reasoning budget. Detects your available models and records a workspace preference that overrides the skill defaults. Use for /setup-pstack, "configure pstack models", "pstack budget", or changing pstack's model choices.
---

# Setup pstack

Read the [OpenClaw runtime contract](../poteto-mode/references/openclaw.md) before running.

Inspect available model IDs with `openclaw models list`. Read existing pstack preferences in workspace AGENTS.md. Preserve unrelated instructions and existing per-role choices. Do not infer availability from a model family name.

Offer large (xhigh), medium (high), or small (medium) as target effort; use supported thinking levels only. Present a table for feature/refactoring, bug fixes, performance, hillclimb, judgment/prose, arena runners, arena cross-judge pool, swarm workers and interrogate reviewers. Map actual model IDs separately from effort; never invent an effort suffix. Use inherited defaults when no override is wanted. For panels list one entry per seat; for cross-judging prefer a different vendor and say when none is available.

Show the proposed mapping. After agreement, update only the pstack section in workspace AGENTS.md, once; reread it to verify. This configures role selection by skills, not gateway provider settings. If the project lacks real-app or formal verification, offer the corresponding create-verification-skill or create-formal-verification-skill separately.
