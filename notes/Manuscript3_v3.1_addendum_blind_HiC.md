# Manuscript 3 — v3.1 addendum: twelve blind Hi-C maps (L4305–L4329)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 28 December 2026 · draft for merging into v3.1 · Not for medical use

This addendum supplies new §§3.31–3.35, a replacement limitations paragraph, and an abstract sentence. It covers seven rounds in dcf-genefinder (branch `L4305-newcell-hic`). Two were void (L4305, L4313); the other five graded **32 predictions, 20 passed**. Every map was chosen by frozen code that was hashed and pushed before any candidate was listed. The references are the same two in every round, both independent of H1/HFFc6:
- **Rp:** T-cell 36 h CTCF peaks, ENCFF258BCQ;
- **Rc:** T-cell 36 h CTCF ChIA-PET anchors, top 28,270 loops of ENCFF483FUL.

Genes: GENCODE v49 basic. Gene sets: KPORE 79, Kaux 17. Method: `dcf_anchor.py` unchanged, 50 matched genes, 10,000 sets.

---

### 3.31 Choosing unseen maps (L4305, L4309, L4313; method)
- **The selection rule had to be repaired twice.**
  - L4305 (void): a dataset-order rule picked two shallow tissue maps.
  - L4309: a name-based exclusion let two T-cell subtypes through. It became a blind repeat of the T-cell exception (§3.25): all-loop deficit p ≤ 0.0007 in both; peak-anchored excess p = 0.60 and 0.27; 3 of 6.
  - L4313 (void): an organ clause left one eligible map.
- **The final rule (L4317 on)** keeps a map only if all of these hold:
  - its ENCODE biosample term is new;
  - it is not an immune or endothelial lineage, and not a cell line;
  - its file is at least 1.1 MB, a proxy for 20,000 loops;
  - it is the largest map of its organ.

### 3.32 New tissues (L4317, L4321; 10 of 13, blind)

| map | all-loop deficit (p_lower) | excess, Rp (p) | excess, Rc (p) |
|---|---|---|---|
| chondrocyte | 0.0045 | +0.058 (0.14) | +0.100 (0.018) |
| ascending aorta | 0.0045 | +0.011 (0.46) | +0.054 (0.15) |
| heart RV, inferior | 0.19 | +0.080 (0.061) | +0.094 (0.024) |
| sigmoid colon | 0.0002 | +0.011 (0.45) | +0.081 (0.048) |
| prefrontal cortex | 0.0013 | +0.003 (0.52) | +0.061 (0.11) |

- **The key prediction failed in all five maps.** That prediction was a pore K⁺ excess at Rp-anchored loops (p < 0.05).
- **The excess is larger with Rc in every map.** In L4321 this was pre-registered and passed 3 of 3, mean gap +0.047.

### 3.33 The gap is loop identity, not loop count (L4325; 4 of 9, blind)
- **The comparison:** the Rc excess against 100 random subsets of the Rp-kept loops, each the same size as the Rc-kept set.
- **Size-matched control:**
  - cardiac septum and psoas: the Rc excess exceeded all 100 subsets;
  - aorta: it did not (percentile 0.66).
  - By the rule fixed in advance (2 of 3), *which* loops carry ChIA-PET support matters, not how many there are.
- **Gap:** held in 2 of 3 maps.
- **All-loop deficit:** failed in all three of these muscle maps.

### 3.34 Muscle is not a clean exception (L4329; 3 of 4, blind; half void)
- **Muscle side, 1 of 2:**
  - esophagus muscularis lacked the all-loop deficit, as predicted;
  - a second heart-RV map showed it (p = 0.012), unlike the first (§3.32, p = 0.19).
- **Non-muscle side:** both maps (breast epithelium, posterior vena cava) failed QC, keeping only 7–11% of loops under either reference, so it was not graded.
- **Reading:** the muscle pattern of §3.33 is read as sample variation, not tissue biology.
- **Gap:** held in both graded maps.

### 3.34b A lineage-matched reference (L4333, L4337; 2 of 4, one map)
Colon had no unseen map left (L4333 void). Of the organs with a lineage-matched ENCODE CTCF ChIA-PET, only prostate
gland was eligible (L4337, RWPE1 reference). The matched ChIA-PET excess was +0.048 (p = 0.14), smaller than with the
T-cell ChIA-PET reference (+0.075, p = 0.049). The all-loop deficit replicated (p = 0.0019). One map leaves the
lineage question open. The matched "peaks" comparison was uninformative because the ChIA-PET peak call covered 84% of
loops.

### 3.35 Summary of the blind Hi-C extension

| quantity | blind result |
|---|---|
| pore K⁺ excess, loops on T-cell CTCF **peaks** (Rp) | 0 of 8 pre-registered maps significant (L4121, L4309, L4317, L4321) |
| excess larger with ChIA-PET anchors (Rc) than with Rp | **7 of 8** pre-registered (L4321, L4325, L4329); 5 of 5 more as development |
| Rc excess beyond size-matched Rp subsets | 2 of 3 pre-registered; 10 of 10 more as development or descriptive |
| all-loop pore K⁺ deficit | **9 of 14** blind Hi-C maps (L4121, L4309–L4337); misses: 3 in L4325, heart RV (L4321), esophagus muscularis (L4329) |
| pore > auxiliary excess | 4 of 5 pre-registered (L4121; L4309 ×2, Th1 failed; L4317 ×2) |

---

### Replacement limitations bullet (replaces "Primary cells are the boundary (v3.0)")
**Reference dependence (v3.1).** In thirteen blind Hi-C maps (HUVEC plus the twelve of L4309–L4329), the CTCF-anchored excess:
- is **not** found when "CTCF-anchored" means overlapping CTCF ChIP-seq peaks from another cell type (0 of 8 pre-registered maps significant);
- is consistently larger when anchors must be supported by CTCF ChIA-PET (7 of 8 pre-registered);
- has a size-matched control indicating that the ChIA-PET-supported loops themselves carry it.

The claim is therefore limited to **ChIA-PET-confirmed CTCF loops**. Both references come from T cells, so a cell-matched ChIA-PET reference is the decisive next test.

The all-loop deficit (9 of 14) is the more general result. It varies between samples of the same tissue (two heart-RV maps disagree). The T-cell exception (§3.25) reproduced blind in two further T-cell subtypes.

### Abstract sentence (add after the T-cell sentence)
"In twelve further blind Hi-C maps from new tissues, the excess was absent when CTCF anchors were defined by ChIP-seq peaks from another cell type, but larger in 7 of 8 pre-registered maps when anchors required CTCF ChIA-PET support. A size-matched control attributed this to loop identity rather than loop number. The all-loop deficit replicated in 9 of 14 maps."

---

## Summary
This addendum folds L4305–L4329 into Manuscript 3 as §§3.31–3.35, a new limitations bullet and one abstract sentence. The manuscript's claim narrows and sharpens:
- the pore K⁺ excess lives at **ChIA-PET-confirmed** CTCF loops, not at loops that merely overlap CTCF peaks;
- the all-loop deficit is the more general, replicated result.

Record contribution: 36 graded, 22 passed (L4305–L4337).

## Potential leads for future research
- **[L4333 cell-matched ChIA-PET reference]** For the remaining eligible tissues, use a CTCF ChIA-PET reference from a *matched* lineage (e.g. a muscle or neural ChIA-PET from ENCODE, if one exists) instead of T-cell anchors. This is the decisive test of the reference-dependence limit.
- **[Loop strength]** If the loop files carry contact counts or scores, test whether Rc-kept loops are stronger than Rp-only loops. This would explain the identity effect without invoking biology.
- **[v3.1 assembly]** Merge these sections into the main file and renumber the figure caption. Keep v3.0 frozen as the outside-reader copy.
