# DCF scan of GitHub and Google Drive, and what was pursued
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 15 December 2026

## 1. What was scanned
- **dcf-math** at `ee7c673` (before today's commits) and **dcf-genefinder** at `3a2af14` (L4149 pre-registration). Both cloned; push to dcf-math works.
- **Google Drive:** your DCF folders (`11-3-2026 handoff`, `11-8-2026 handoff`, `Gene zips`, `October 2026 DCF PHONE`, phone bundles to L3001). **Nothing in Drive is newer than about 9 November.** The December round material (L4113–L4149) and any uploaded files for them are not there. No personal files were opened.
- **Not reachable from this workspace:** NCBI, ENCODE and the other data hosts return HTTP 403 through the proxy. Every round that needs a download is blocked until you upload the files to Drive or add the hosts under Settings > Capabilities.

## 2. Ledger integrity (offline, exact)
| repo | rows | latest row matches the file | notes |
|---|---|---|---|
| dcf-genefinder | 76 | 75 | the one other is the annotated row `dcf_anchor.py (L4053)` |
| dcf-math | 421 | 403 | 4 files carry amendment rows and were checked by hand (each matches its amendment row); 14 rows are annotations or cross-repo paths that automatic matching could not resolve |
No file in either repo matches a ledger row it should not.

## 3. Things that do not agree (please resolve)
- **Your handoff says L4141 is frozen and waits on 3 genomes.** `rounds_out/` in dcf-genefinder already holds `L4141_tool_output_H1–H3.txt` and `L4141_grade_output.txt` with "TOTAL 8 of 12" (H1 fails G1, G3, G4; H2 fails G4; H3 passes all). I did not re-grade it.
- **The record line in the dcf-math README stops at L4137** (720 of 1,001, plus 3 split). L4141 (8 of 12) and L4145/L4149 are not counted there.
- **Round number:** the handoff says the next round is L4145; both ledgers already contain L4145 and L4149. I used **L4153**.
- **The Project file `2305.05022v2.pdf` is Cohen's "Fractal uncertainty in higher dimensions", not the Masáková–Pelantová paper** the field-scan plan cites for [Midy base φ]. That lead cannot be pre-registered from the Project as it stands.

## 4. Done today
- **L4153 [period-triangular replication, n = 41–48]:** pre-registered, hashed, pushed, run, graded: **3 of 3**. Report: `rounds/L4153_report.md`.

## 5. Leads blocked, and the exact thing each needs
| lead | needs |
|---|---|
| **L4149** E. coli isolates, real R10.4.1 assemblies | the long-read-only assemblies from figshare 10.6084/m9.figshare.25472167.v1 (frozen; harness ready) |
| **L4141** | confirm whether the three GC-rich genomes were already graded (see §3) |
| **[T-cell activation] / [HUVEC Hi-C]** | ENCFF483FUL, ENCFF258BCQ; ENCFF108FUH, ENCFF174NVV |
| **[Fish TrpD] / [MAG tiers]** | protein / genome downloads (names in H5 and the field scan) |
| **[Midy base φ]** | the Masáková–Pelantová paper |
| **Phone 6.25 / visual microphone** | your tone test at 240 fps |

## Summary
- **Both repos are consistent with their ledgers,** and one new replication (L4153, 3 of 3) was completed end to end.
- **Every other open round needs a file that this workspace cannot download.** The list is in §5.
- **Four records disagree** (L4141 status, README record line, next round number, the Midy paper); they are in §3.

## Potential leads for future research
- **[Record reconcile]** Update the README record through L4153 once L4141 and L4145/L4149 are settled.
- **[Upload to Drive]** Put the L4149 assemblies and the four ENCODE files in a Drive folder; they can then run in one session.
- **[Allow hosts]** Add eutils.ncbi.nlm.nih.gov, ftp.ncbi.nlm.nih.gov, www.encodeproject.org and figshare.com under Settings > Capabilities.
- **[Null v2] / [Period 49–56]** from `rounds/L4153_report.md`.
- **[Quarantine scan]** Run the red-flag scanner from the 4 December plan over the Project docs and the `grok_report` PDFs (they report p < 10⁻³¹⁸¹ and "Device #1").
