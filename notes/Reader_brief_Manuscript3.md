# Reader brief: "Pore-forming potassium-channel genes sit at CTCF-bound chromatin loop anchors across human cells and tissues"
### Gary NOMEREMORTAL Mason (ORCID 0009-0008-9235-4493) · Manuscript 3 v3.0 · code and data DOI 10.5281/zenodo.24234794 (all versions)

**What it claims, in one paragraph.**
- **The finding:** the start sites of genes for pore-forming K⁺ channels (79 genes: Kv, K2P, Kir, KCa) sit at the ends of CTCF-anchored chromatin loops more often than the start sites of genes matched for length and local gene density.
- **Where it holds:**
  - ten cell lines (CTCF ChIA-PET; dependence-aware p = 0.008);
  - a blind iPSC line (WTC11);
  - motor neurons, astrocytes, colon and muscle (CTCF-anchored Hi-C loops; p = 0.0008 to 0.005 under three independent CTCF references).
- **Where it does not:**
  - primary endothelium (HUVEC): no excess in ChIA-PET; in Hi-C, positive but not significant (blind, §3.30);
  - T-cell Hi-C at the T cells' own CTCF peaks.
  - Activated T-cell ChIA-PET does show it (§3.28–3.29).
- **Always:**
  - auxiliary K⁺ subunits never show it;
  - across *all* Hi-C loops the same genes are depleted, so the signal belongs to CTCF-anchored loops specifically.
- **How it was tested:**
  - every prediction was hashed and frozen before running, and outputs were committed before grading;
  - failures stand: the T-cell blind confirmation (L3877) and HUVEC H1 (L4121) both failed and are reported.

**What I would like from you (three questions).**
1. Is the matched-gene test adequate (length and density matching, 50 neighbours, gene resampling)? Or does it miss a confounder, such as expression, replication timing, CpG islands or TAD position?
2. Is the boundary best read as cell type, assay, or loop-calling depth? Cell lines and neural/glial cells show the excess; primary endothelium and resting T cells do not.
3. Journal fit: NAR Genomics and Bioinformatics, Genome Biology and Evolution, or a bioRxiv preprint first?

**Where everything is.**
- **Draft:** `notes/Manuscript3_CTCF_nerve_metal_genes_v3.0.md`.
- **Every test:**
  - dcf-math, L3705–L3997: `preregistrations/` and `rounds/`;
  - dcf-genefinder, L4117 and L4121: `preregistrations/` and `rounds_out/`.
- **Tool:** `dcf-genefinder/dcf_anchor.py` (any gene list, any loop file; self-tests included).
- **Gene lists:** `dcf-genefinder/genesets/`.

**Known limits** (stated in the draft):
- Association, not mechanism.
- The Hi-C CTCF splits use CTCF references from other cells, not CTCF ChIP from the same sample.
- A ±5 kb window around each gene start.
- Cells are not independent.
- One sample per primary-cell condition.
- Not for medical use.
