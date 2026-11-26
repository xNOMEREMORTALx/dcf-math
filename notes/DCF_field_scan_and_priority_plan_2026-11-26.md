# DCF field scan: prior art, novelty, and the highest-value next moves
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 26 November 2026 (after L4001)

**What was scanned.**
- **The whole claude.ai Project:** the H1–H8 handoff; the older framework, master-formula, audit and LLM-log files; the paper drafts; and the research PDFs:
  - Xu et al. 2024 and Minev et al. 2025 (Fibonacci anyons);
  - Cuerda et al. 2024 (plasmonic quantum metric);
  - Loehr/Fischer (colloidal topological transport);
  - Khan/Wiest 2024–2025 (microtubules and anaesthesia);
  - Salari et al. 2024 and 2026 (biophotons);
  - Masáková and Pelantová 2024 (Midy's theorem in base φ);
  - Drews/Seppelt (Au–Xe);
  - the NASA Cs–Hg report;
  - the nanomaterials review.
- **The current literature, one search per DCF thread,** asking for each: is it already known, what is still new, and what would move the field most.

---

## 1. Bottom line (three moves)
1. **Manuscript 3 (K⁺-channel genes at CTCF loop anchors) is the most novel and most useful thread.**
   - No prior report of this result turned up.
   - The method (a matched-gene, dependence-aware null) answers a known weakness of standard enrichment tools.
   - Finish L4005/L4009, then publish it. Ship `dcf_anchor` as a tool.
2. **Move future pre-registrations into peer-reviewed pre-registration** with PCI Registered Reports.
   - It accepts Registered Reports across all of STEM, including studies of existing data.
   - DCF's discipline then gets an outside stamp *before* results. That is the single biggest credibility upgrade available.
3. **Re-position Manuscripts 1, 2 and 4 against prior art found today.**
   - Each has an older, published core idea.
   - DCF's contribution in each is the calibrated, blind, label-free *test* of that idea, not the idea itself.
   - Framing them this way prevents rejection for rediscovery.

## 2. Novelty check, thread by thread
| thread | DCF claim | prior art found | what stays new | action |
|---|---|---|---|---|
| **M3: K⁺ genes at CTCF anchors** | pore-forming K⁺ genes sit at CTCF-bound loop anchors beyond matched genes; partners avoid gene starts | none found for this gene-family result. Related methods: ChIP-Enrich (gene-length bias), Loopsim (loop-profile null), regioneR/LOLA | the finding, the matched null, the reference controls | **top priority:** L4005/L4009 → v3.0 → bioRxiv; `dcf_anchor` |
| **M1: iron–sulfur ladder** | C-x₂-C-x₂-C-x₃-C density sorts genomes by energy metabolism | **FEMS Microbiol Lett 239:117 (2004), DOI 10.1016/j.femsle.2004.08.027:** CX2CX2CX3C abundance in 120 genomes correlates with methanogenesis and anaerobiosis (r = 0.82). This predates Campbell et al. 2019, which the handoff lists as closest | four calibrated tiers, blind 35/37, large-enzyme vs small-ferredoxin (5.3× vs 0.99×), eukaryote Ladder-P 10/10, "information iron" switch | cite the 2004 paper as the closest prior art; reframe as "a known correlation turned into a calibrated, blind classifier"; benchmark on MAGs against DRAM/METABOLIC |
| **M2: nerve metal chemistry** | E→K in domain III marks the step to nerve NAV1; NAV1 lost in sea urchin and acorn worm | the DEEA (NAV2) → DEKA (NAV1) transition is established; some animal groups lost NAV1 entirely (Senatore et al., Front Physiol 2018); cnidarians evolved Na⁺ selectivity separately (Gur Barzilai et al., Cell Rep 2012) | label-free, phone-sized rules with a blind record of 149/181; battery ratio; neural-kit rule; NALCN ring survey | **split:** a methods/benchmark paper (main); evolution findings reported as independent confirmation, citing Zakon, Senatore and Moran |
| **M4: cryptochrome chain** | aromatic TrpD = cryptochrome-type | a 4th electron-transferring Trp conserved exclusively in animal cryptochromes and (6-4) photolyases (Chem Commun 2015); Tyr as the 4th donor in *Chlamydomonas* (Biophys J 2016); tetrad distribution across kingdoms (J Mol Evol 2020) | the quantified rule (2,564 PANTHER proteins, 98.6%); fish class I photolyase H→Y | short note: "large-scale test of a known marker plus a fish exception"; the **fish H/Y blind test** is the new part |
| **Midy for composites (L3601)** | exact rule via 2-adic valuations of factor periods | characterised already: Martin, Integers 7 #A03 (2007); García-Pulgarín, Integers (2009); Lewittes (2007) | little | do not claim; cite these |
| **Square star numbers** | sides 1, 11, 109, 1079…; recurrence | OEIS A006061 and A054318 list the squares and their indices with generating functions | possibly the gcd/Lehmer form and the mod-24 divisibility table (check OEIS comments and zbMATH) | lead [N2] before any submission |
| **Midy in base φ** | (not yet a DCF thread) | Masáková and Pelantová 2024 (in the Project) open Midy for Rényi β-expansions and characterise primes for β = φ | **genuinely open frontier** next to DCF's reciprocal and Fibonacci work | new math lead (§4) |
| **Physics files** | older drafts: "Device #1" topological processor, 2048-bit Shor, 401 Hz braiding | Project file "Mapping the territory" already notes plasmons are damped classical modes and cannot host anyons; the Fibonacci-anyon papers (Xu 2024, Minev 2025) run on superconducting qubits | none as claimed | **retire** these claims; keep the papers as reading |
| **Brain light** | (older threads) | Salari et al. 2026 (in the Project): extracranial "brain UPE" signals are dominated by light leakage, and the skull blocks < 600 nm | — | do not build on head-photon claims |

## 3. Ranked plan, by usefulness to the field
**Criteria:** novelty × strength of evidence × size of audience ÷ cost.

| rank | move | why it is high value | first concrete step |
|---|---|---|---|
| 1 | **Finish and publish Manuscript 3** | new result, replicated across cell lines and tissues, with honest downgrades | Gary downloads ENCFF483FUL, ENCFF258BCQ, ENCFF108FUH, ENCFF174NVV → run the frozen L4005/L4009 |
| 2 | **PCI Registered Report (Stage 1) for the next Manuscript 3 study** (loop-partner identity with H3K27ac; heart Hi-C / KCNMA1) | outside reviewers approve the plan before data; secondary-data RRs are allowed with a no-prior-access statement | draft the Stage 1 from the existing pre-registration template; do **not** download the H3K27ac/heart files first |
| 3 | **`dcf_anchor` as a public tool** | gene-set-at-loop-anchor testing with a matched null is a real gap: ChIP-Enrich shows length bias inflates standard tests; Loopsim models loops, not gene matching | pre-registered reproduction test: `dcf_anchor` must reproduce the L3869/L3979 numbers exactly; then an application note (JOSS or Bioinformatics) |
| 4 | **Manuscript 1, with the 2004 prior art and a MAG benchmark** | energy lifestyle of unculturable microbes; DRAM and METABOLIC annotate pathways, while the ladder gives a one-number tier from raw DNA | blind test: tier calls on MAGs of known taxonomy vs DRAM/METABOLIC pathway calls, pre-registered |
| 5 | **Manuscript 2 as a methods paper** | phone-sized, label-free channel classifier with 29 blind tests is useful to non-model-organism genomics | rewrite the introduction around Zakon, Senatore and Moran; the rule audit (H5 lead 13) |
| 6 | **Manuscript 4 fish H/Y blind test** | the only clearly new biology in the cryptochrome thread | NCBI/UniProt downloads for *Sander*, *Pungitius*, *Trematomus*, *Morone*, *Sebastes*, *Epinephelus* |
| 7 | **Midy property in base φ** | open, small and pure; builds on DCF's Fibonacci/reciprocal expertise and a paper Gary already holds | pre-register: which primes q have the Midy property in base φ up to a bound, using Masáková–Pelantová's criterion, before computing |
| 8 | **Period-null tool** (from L4001) | turns "this number is special for its period" into a priced claim | phone menu item; replication range 41–48 |

## 4. New pre-registrable rounds (proposed numbering)
- **L4013 [dcf_anchor reproduction]:** the packaged tool reproduces L3869 (ten cell lines, KPORE p = 0.008) and L3979 (p = 0.011) to the third decimal. Any mismatch is a tool bug, fixed before release.
- **L4017 [MAG energy tiers]:** on ≥ 20 MAGs of known taxonomy and lifestyle (not in `seen_accessions.txt`), the tier call agrees with lifestyle at ≥ 80%, and more often than a single DRAM hydrogenase/PFOR presence flag.
- **L4021 [Fish TrpD]:** predict H vs Y at TrpD for unseen fish class I photolyases, by lineage, before download.
- **L4025 [Midy in base φ]:** count the primes q < 10⁴ with the Midy property in base φ; predict the count's order of magnitude and its split by q mod 5 from their theorem before computing.

## 5. What to stop or retire
- **Physical-device claims** from older LLM drafts ("Device #1", topological processor, 2048-bit Shor in 16 days, 401 Hz/2700 Hz beat signatures). They fail the Project's own untrusted-by-default policy and the physics (plasmons are classical, damped modes).
- **Numerical bridges between digit patterns and chemistry/biology** (e.g. 1/79 → 54 = Xe). Already labelled [D] or [✗]; keep them out of manuscripts.
- **Head/brain photon claims.**

## 6. Practical blockers
- **Push access to dcf-math** was refused in the last session. Commits L4001–L4009 are local, with a patch delivered.
- **The claude.ai Project is over its size limit.** Removing duplicate paper drafts (v0.35–v0.37) and old handoff copies would free room for new docs.

## Summary
- **Manuscript 3 is DCF's most novel and useful result.** Finish its two data tests, publish it, and release `dcf_anchor`.
- **Manuscripts 1, 2 and 4 each have older prior art** that must be cited (2004 FEMS iron-sulfur motif survey; DEEA→DEKA sodium-channel evolution; the 4th cryptochrome tryptophan, 2015–2016). Their value is the calibrated, blind, label-free testing.
- **The Midy-for-composites rule and the square-star sequence are already published.** Midy in base φ is an open neighbouring problem.
- **Peer-reviewed pre-registration (PCI Registered Reports) is the strongest way** to make DCF's method count outside the project.

## Potential leads for future research
- **[T-cell activation] / [HUVEC Hi-C]:** run the frozen L4005/L4009 when the files arrive.
- **[PCI RR Stage 1]:** loop-partner identity and heart Hi-C as a Registered Report.
- **[dcf_anchor release]:** L4013 reproduction test, then an application note.
- **[MAG energy tiers]:** L4017 blind benchmark against DRAM/METABOLIC.
- **[Prior-art rewrite]:** Manuscripts 1, 2 and 4 introductions, with the citations below.
- **[Fish TrpD]:** L4021.
- **[Midy base φ]:** L4025.
- **[N2]:** OEIS/zbMATH check of the gcd/Lehmer and mod-24 star-grid claims.

## Sources
- FEMS Microbiology Letters 239:117–123 (2004), CX2CX2CX3C motif abundance in 120 prokaryotic genomes: https://doi.org/10.1016/j.femsle.2004.08.027
- Campbell, Bennett, Silberg 2019, Front Energy Res 7:79: https://www.frontiersin.org/articles/10.3389/fenrg.2019.00079
- Senatore et al. 2018, Front Physiol 9:1406 (Nav1/Nav2 evolution): https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2018.01406/pdf
- Zakon 2012 PNAS (Nav origins; DEEA ancestral pore): https://pmc.ncbi.nlm.nih.gov/articles/PMC3386883
- Gur Barzilai et al. 2012, Cell Reports 2:242 (convergent Na⁺ selectivity): https://pmc.ncbi.nlm.nih.gov/articles/PMC3809514
- Chem Commun 2015, 4th electron-transferring Trp in animal cryptochromes and (6-4) photolyases: https://pubs.rsc.org/en/content/articlelanding/2015/cc/c5cc06276d
- Nohr et al. 2016, Biophys J 111:301 (aromatic tetrad; Tyr in *C. reinhardtii*): https://pmc.ncbi.nlm.nih.gov/articles/PMC4968396
- J Mol Evol 2020, Trp triad/tetrad distribution: https://link.springer.com/article/10.1007/s00239-020-09965-x
- Lewittes 2007, Integers 7 #A02: https://arxiv.org/abs/math/0605182
- Martin 2007, Integers 7 #A03: https://emis.univie.ac.at/journals/INTEGERS/papers/h3/h3.pdf
- García-Pulgarín 2009, Characterizations of Midy's property: https://www.degruyterbrill.com/document/doi/10.1515/INTEG.2009.019/html
- OEIS A006061 (square star numbers): https://oeis.org/A006061
- Masáková & Pelantová, Midy's theorem in non-integer bases (arXiv:2401.03874; in the Project)
- ChIP-Enrich, NAR 2014: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4117744/
- Loopsim, bioRxiv 2024: https://www.biorxiv.org/content/10.1101/2024.06.03.595407.full.pdf
- PCI Registered Reports reviewer guide: https://rr.peercommunityin.org/help/guide_for_reviewers
- Henderson & Chambers 2022, Ten simple rules for writing a Registered Report: https://pmc.ncbi.nlm.nih.gov/articles/PMC9612468
- METABOLIC, Microbiome 2022: https://link.springer.com/article/10.1186/s40168-021-01213-8
- DRAM: https://www.biorxiv.org/content/10.1101/2020.06.29.177501v1
- Salari et al. 2026, bioRxiv, extracranial biophoton claims (in the Project)
