# DCF Leads, Part 1 of 3: biology, genomes and the four manuscripts
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 3 December 2026 (scan of the project after L3997)

**What this is.** A prioritised list of biology leads, taken from the project handoffs (H5–H8, 24 November), the round log (L3177–L3997) and the open items in the earlier reports. Each lead says what to do, what it needs, and why it matters.

**Labels:**
- **[Now]** data and code are in hand;
- **[Data]** needs a download you can make;
- **[Partner]** needs a lab or collaborator;
- **[Writing]** is writing work.

**Record so far: 623 of 870 pre-registered predictions passed, plus 3 split.**

---

## 1. Where each manuscript stands
| manuscript | core result (blind-supported) | status | single next step |
|---|---|---|---|
| **1. Iron–sulfur ladder** | One motif, C-x₂-C-x₂-C-x₃-C, sorts microbial genomes into four energy tiers: 35/37 blind, ρ = 0.962. Its proline-ending form (Ladder-P) sorts protists 10/10. | v0.12, submission plan written | an outside reader, then bioRxiv |
| **2. Nerve metal chemistry** | Ion-selectivity rules read from sequence alone: 149/181 blind. Na/Ca are swapped in only 4 of 23,994 calls. The E → K letter marks nerve-type sodium channels. | v0.21 | split into methods and evolution papers, then an outside reader |
| **3. K⁺ genes at CTCF loop anchors** | Pore-forming K⁺-channel genes sit at CTCF-bound loop anchors in 10 cell lines, iPSC (blind) and four tissues, with a replicated loop-partner signature. | v2.9 | the two data tests below, then freeze v3.0 |
| **4. Cryptochrome tryptophan chain** | An aromatic TrpD marks cryptochromes in 98.6% of 2,564 proteins; the chain predates nerves. | v0.7 | the fish H/Y blind test |

## 2. Leads in priority order
| # | lead | label | what to do | why it matters |
|---|---|---|---|---|
| B1 | **T-cell activation time course** | [Data] | Download ENCSR731OFF: loops **ENCFF483FUL**, peaks **ENCFF258BCQ**. Pre-register that the K⁺ anchor excess rises with activation time (resting and 36 h: none; 7-day: present, as in L3979, p = 0.011). | It settles whether the T-cell result is a cell-state effect or a mixed-sample artefact; this is the main open weakness of Manuscript 3. |
| B2 | **HUVEC Hi-C** | [Data] | Download **ENCFF108FUH** (dilution Hi-C) and **ENCFF174NVV** (intact Hi-C). Run all loops plus the three CTCF references, exactly as for the tissues. | It is a new cell type under the strongest assay, and closes the "not tested by Hi-C" gap. |
| B3 | **Loop partners: enhancers or insulators?** | [Data] | Get an H3K27ac narrowPeak file from colon or motor neurons. Pre-register the share of non-promoter partner ends that overlap H3K27ac against matched genes. | If the partners are CTCF-only insulators, K⁺ genes sit at insulated boundaries, a testable model for why they stay silent outside excitable cells. |
| B4 | **Pore minus auxiliary, pooled** | [Now] | A pre-registered paired test across every map already run. The difference has been positive every time. | It turns a repeated observation into one test with a single p-value. |
| B5 | **Kv vs non-Kv on new maps** | [Data] | On the B1–B2 maps, predict that the non-Kv families (K2P, Kir, KCa) show a larger excess than Kv. | It is a falsifiable family-level prediction. |
| B6 | **KCNMA1 in heart/muscle Hi-C** | [Data] | Find a heart Hi-C loops file. KCNMA1 (mitochondrial BK channel) is the most-anchored K⁺ gene. | Mitochondria-rich tissue is the natural place to test it. |
| B7 | **Fish H/Y blind test (Manuscript 4)** | [Data] | Predict TrpD (H or Y) in photolyases of *Sander*, *Pungitius*, *Trematomus*, *Morone*, *Sebastes* and *Epinephelus*, then download from UniProt and grade. | It is the last data step for Manuscript 4. |
| B8 | **Metagenome energy tiers** | [Data] | Run the iron-ladder tier call on metagenome-assembled genomes of known taxonomy first, then on unculturable bins. | It gives the energy lifestyle of microbes nobody can grow, which is a real use for other labs. |
| B9 | **Long-read assemblies** | [Data] | Measure the gene finder on nanopore/PacBio assemblies (homopolymer errors). | It is a known blind spot for every gene finder. |
| B10 | **CTCF v2 blind** | [Data] | Run the relaxed CTCF finder on fresh proteomes. | It is carried from L3713. |
| B11 | **Information iron × cryptochromes** | [Now] | Do DNA-repair [4Fe-4S] enzymes and cryptochrome FAD chains co-occur across genomes? Pre-register first. | It links two of the project's blind-supported markers. |

## 3. Writing leads
| # | lead | label | step |
|---|---|---|---|
| W1 | **Outside readers** | [Writing] | One reader per manuscript, using `Reader_brief_Manuscript2.md` as the template. Manuscript 1 first. |
| W2 | **Manuscript 3 Figure 3** | [Writing] | A forest plot of p and excess across all maps and the three CTCF references, plus partner fractions. |
| W3 | **Manuscript 2 split** | [Writing] | Methods paper (rules and blind tests) plus evolution paper (E → K, NALCN, battery ratio). Audit the absence claims against standing rules 4–8 first. |
| W4 | **Note G v1.3** | [Writing] | Update the gene-finder note with v2.32 and the 140/143 code record. |
| W5 | **Releases** | [Writing] | dcf-math v1.4.0 and dcf-genefinder v1.3.0 on Zenodo (H4 §5); check the v1.3.0 DOI. |

## 4. Closed biology leads (do not reopen without a new idea)
| lead | why it was closed |
|---|---|
| Iron predicts selenocysteine within anaerobes | blind ρ = −0.10 (L3165); the shared factor is oxygen |
| SECIS hairpin-energy filter | AUC ≤ 0.69 (L3157) |
| "Long 3′ UTR → brain" | 67% blind; 75% was needed |
| Six-fold channels at CTCF anchors | failed in new ChIA-PET (L3989) |
| Symmetry-order scaling of the anchor excess | non-K⁺ tetramers blind, p = 0.93 |
| "Neural lineage only" | colon and muscle show it too |
| Magnetosome genes in animals | ordinary protein families |
| 7/78/79/401 patterns in K⁺ results | definition- and threshold-dependent (L3925) |
| Metal mass/proton/neutron numbers as DNA intervals | 0 of 7; codon control 35/35 (L3253) |
| Kozak −3 start rule | 0 of 3 (L3313) |

## Summary
- **The biology has four manuscripts with blind support.**
  - Manuscript 1 needs only an outside reader.
  - Manuscript 3 needs two downloads (B1 and B2) to freeze.
  - Manuscript 4 needs one blind test (B7).
- **The highest-value next action** is B1 and B2. Four files from ENCODE would settle the open T-cell question and add a new cell type.

## Potential leads for future research
- **[B1] T-cell activation** and **[B2] HUVEC Hi-C**: decisive for Manuscript 3.
- **[B3] Partner identity:** enhancers vs insulators.
- **[B7] Fish TrpD blind test:** completes Manuscript 4.
- **[B8] Metagenome energy tiers:** the most reusable application.
- **[W1] Outside readers:** Manuscript 1 first.
