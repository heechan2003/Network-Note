# Approved Vault Baseline Exceptions

This companion record documents explicitly approved inventory changes without
rewriting the immutable import baseline in `vault-baseline.json` or
`vault-baseline.md`.

The standard baseline command automatically reads
`vault-baseline-exceptions.json` when it is next to
`vault-baseline.json`. An exception applies only when its path, content kind,
and SHA-256 digest exactly match a file in the original baseline. All other
inventory decreases remain regressions.

## Untitled canvas

- Path: `Untitled.canvas`
- Baseline kind: `canvas`
- Baseline size: zero bytes
- Baseline SHA-256:
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Baseline issue: `invalid_canvas` because the canvas was empty
- Deletion commit: `2e92978b09476b0e7609bfce227c7309db067be1`
- Approval date: 2026-07-28
- Decision: the vault owner explicitly accepted permanent removal of the empty
  canvas after Batch 013

### Rollback

Restore the exact zero-byte `Untitled.canvas` from commit
`40897b1ef0c9d4cf09452f65b6ad0e4792c04ee7`, remove the corresponding entry
from `vault-baseline-exceptions.json`, and commit both governance changes
independently. Then rerun the baseline and strict audits.
