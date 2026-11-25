# Release v1.4.0 (dcf-math) and v1.3.0 (dcf-genefinder): notes to paste into GitHub (25 November 2026)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework

## dcf-math v1.4.0: release description (copy everything between the lines)
---
**DCF v1.4.0 (rounds L3817–L4001).** Pre-registered tests: **625 of 873 predictions passed overall, plus 3 split;** biology audit 290 of 397. Every failure is kept.

**New since v1.3.0:**
- **Manuscript 3 v2.9: pore-forming potassium-channel genes sit at CTCF-bound chromatin loop anchors.**
  - **Where it holds:** ten cell lines (p = 0.008); WTC11 iPSC, blind (p = 0.006); 7-day-activated T cells (p = 0.011); CTCF-anchored Hi-C loops in motor neurons, astrocytes, colon and muscle under three independent CTCF references.
  - **Specificity:** auxiliary subunits, non-K⁺ tetramers (blind), six-fold channels, mitochondrial OXPHOS genes (blind) and resting-potential transporters (in tissues) show no excess.
  - **Loop-partner signature:** K⁺-gene loops end at other gene starts half as often as matched genes' loops (p = 0.0001), replicated blind in T cells.
  - **Honest downgrades:** the neural-lineage reading, the T-cell assay reading (L3953 → L3961), and T cells are mixed.
- **Mathematics:** the period-24 / 2701 enumeration (L3985). **L4001, a pre-registered test,** finds that triangular numbers with periods 25–40 occur at the rate density predicts (8 observed, 5.5 expected; 2 of 3 pass), so the period-24 triangulars are ordinary.
- **Manuscript 4 v0.7** (cryptochrome chain; fish H/Y at TrpD, descriptive).
- **Phone:** `phone/dcf_visualmic.py`, the visual microphone (sound from slow-motion video), validated on synthetic video.
- **Pre-registrations frozen before data:** L4005 (T cells at 36 h activation) and L4009 (HUVEC Hi-C).

Not for medical use.
---

**Asset to attach:** `phone/dcf_phone_bundle_6.20.zip`.

## dcf-genefinder v1.3.0: release description
---
**dcf-genefinder v1.3.0.**
- **dcf_cryreader.py:** the chain type is now called by the family rule (L3829): an aromatic TrpD (W/Y/F) means cryptochrome-type, otherwise photolyase-type. It is right for 2,527 of 2,564 PANTHER-classified proteins (98.6%); blind, 40 of 40 confident cryptochromes.
- **README:** version line corrected to gene finder v2.32.

Not for medical use.
---

## Steps (Gary)
1. GitHub → dcf-math → Releases → "Draft a new release" → tag `v1.4.0` → paste the description → attach the zip → Publish.
2. The same for dcf-genefinder with tag `v1.3.0` (no asset needed).
3. Send back the two new Zenodo DOIs. Claude then adds them to `CITATION.cff`, the READMEs and the manuscripts.
4. **Also check:** whether the earlier dcf-math v1.3.0 re-release got its own DOI. Look under "Versions" at https://doi.org/10.5281/zenodo.24234794.

## Summary
- **Both release descriptions are ready to paste.** The record line reads 625 of 873 (+3 split), audit 290 of 397.

## Potential leads for future research
- **[CITATION bump]** After Gary publishes, set `version: "1.4.0"` and the date in `CITATION.cff`, and add the new DOIs.
