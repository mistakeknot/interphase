---
name: beads-workflow
description: Deprecated compatibility shim redirecting to clavain:aleph-beads.
---

# Beads Workflow (Shim → `clavain:aleph-beads`)

**Deprecated:** Use **`clavain:aleph-beads`** instead. Interphase hooks remain active.

Fallback (only if `clavain:aleph-beads` is absent): run `bd` from the workspace tracker root with `--actor <agent>` and `update <id> --claim`; close with `bd export -o .beads/issues.jsonl` and `bd dolt commit && bd dolt push` (or `bash .beads/push.sh`).
