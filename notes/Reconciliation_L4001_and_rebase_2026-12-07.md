# Reconciliation note: L4001 used twice; dcf-math rebase
Gary NOMEREMORTAL Mason, 7 December 2026

- **L4001 collision.** Two sessions both used round number L4001:
  - this session: period-triangular test (rounds/L4001_report.md, dcf_pertri_L4001.py);
  - other session: quarantine scan (origin/main 862411d).
  Neither is renamed, because renaming would break the frozen SHA-256 hashes in LEDGER.md. Cite them as **L4001-PT** and **L4001-QS**.
- **Rebase.** Local dcf-math was rebased onto origin/main 862411d. The LEDGER.md conflict was resolved by keeping every row from both sides, with no hash edited. The local branch is ahead by 12 (11 round commits plus this note). Push access for this session was refused, so the commits travel as a patch: `git am dcf-math_local_commits_since_handoff.patch`.
- **Rule going forward.** Before claiming a block of round numbers, check origin/main LEDGER.md. This session continues in dcf-genefinder from L4113.
