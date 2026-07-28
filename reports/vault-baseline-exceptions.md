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

## Retired IT and Windows import

- Approval date: 2026-07-28
- Deletion commit: `6a2b60eebbbfc88e9747dd7408caa0a6095fe573`
- Restore commit: `77cf28c2a3b4986e4afc0fd0704537dc3ccd0a3b`
- Decision: the vault owner explicitly confirmed that the remaining IT
  Department and Windows topics will not be used and removed their OneNote
  import.

The approved baseline removals are:

| Kind | Path | Baseline SHA-256 |
|---|---|---|
| Asset | `Exported image 20260724102945-0.png` | `045603a7a0229756fc2e206aa8ced33a803e7c0d984aa3680fee36da76f42e5f` |
| Asset | `Exported image 20260724102959-0.png` | `1ebf8f3b626abedc0508691e6bbb05fd759b8d8cfc17873b56e8d4027b91827e` |
| Asset | `OneNote/IT/IT/Overview/IT Department - Ink.svg` | `551389de2e17ac78a7f56766627ab6c5da58e313b4f12c776987ce7cde7c54b9` |
| Note | `OneNote/IT/IT/Overview/IT Department.md` | `c7dbc76a71f512dadfb9b34be84aa2a1b8137d637036014f33685ada2ed373a6` |
| Note | `OneNote/IT/IT/Window/Active Directory.md` | `6f6041269e5966a4f64c12b7704ffa98d4a6048ce90799ebb036c02529807c2c` |
| Note | `OneNote/IT/IT/Window/Control Panel.md` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Note | `OneNote/IT/IT/Window/Registry.md` | `b9a60ca4c953b3f30604e4f77d39499e2edb13700a9934fac6b0ff7a85fa6981` |
| Note | `OneNote/IT/IT/Window/Run.md` | `728b29da222a5a5029a2d964eb2779dea3080ef1a7b0c72b916b3c181bdb1f0c` |
| Note | `OneNote/IT/IT/Window/Updates.md` | `3320c26ee32463b5e6590bbb39a7b13cac40646f1d13ee15528168d3b2ca5e58` |

The two root PNGs were referenced only by the retired IT Department and Active
Directory notes. The SVG belonged only to the retired IT Department note.

### Rollback

Restore the exact nine paths above from commit
`77cf28c2a3b4986e4afc0fd0704537dc3ccd0a3b`, remove their corresponding
entries from `vault-baseline-exceptions.json`, and commit the governance change
independently. Then rerun the baseline and strict audits.
