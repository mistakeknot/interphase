---
name: beads-workflow
description: Deprecated compatibility shim redirecting to clavain:aleph-beads — Dolt/Beads issue tracking, structured holds, and session-close handoff.
---

# Beads Workflow (Compatibility Shim)

> **Deprecated:** `interphase:beads-workflow` has been consolidated and modernized into **`clavain:aleph-beads`** (for `bd` 1.1+ Dolt trackers, structured holds, and multi-agent coordination). Load and follow `clavain:aleph-beads` instead. Interphase hooks and phase-gate scripts remain active in this plugin.

## Canonical Target

- **Primary skill:** `clavain:aleph-beads`
- **References:** See `clavain:aleph-beads` (`references/cli-reference.md`, `references/troubleshooting.md`, `references/file-coordination.md`).

## Minimal Inline Fallback (Only If `clavain:aleph-beads` Is Unavailable)

1. Run `bd` from the workspace tracker root containing the active `.beads/` directory.
2. Always pass `--actor <role-or-agent>` and claim work atomically: `bd --actor <agent> update <id> --claim`.
3. Never use removed legacy commands (`bd sync`, `bd daemon`, `--no-daemon`, or `bd doctor --fix --source=jsonl`).
4. Before session close: verify work, run `bd export -o .beads/issues.jsonl` (plus `bd backup sync` if configured), and push tracker state (`bash .beads/push.sh` or `bd dolt commit && bd dolt push`).
