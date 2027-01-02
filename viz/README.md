# DCF Geometry Explorer
*Gary NOMEREMORTAL Mason · DCF · 1 Jan 2027*

Single-file, dependency-free canvas page (`dcf_geometry_explorer.html`). Open it in any browser.

Scenes: (1) SU(3) colour weight diagram, triplet/antitriplet/octet, A₂ lattice, Cornell flux tube with string breaking, baryon Y-junction (Fermat point), hexagram (tagged hypothesis); (2) 600-cell (120 vertices, 720 edges) with the φ-scaled second copy (240 E8 roots in the H₄ projection) and 4-D rotation; (3) unit cells of Fe, Na, Cu, Ag, Au, Pt, Al, Mg, Zn, Ti, C, Si, Po with nearest-neighbour bonds, coordination, packing fraction; (4) electron shells (n², 2n², s/p/d/f, period lengths).

Global: ratio toggles (φ, √2, √3, octave, fifth, …), ratio rings, ratio inspector (distinct distances ÷ shortest, flagged against ticked ratios), scale comparison (quark bound → lattice constants, ratio in octaves and φ-powers).

To extend: push an object onto `SCENES` (`layers[]` with `draw(api)`, optional `points()` for the inspector, `controls[]`, `unit()` for ratio rings); add to `RATIOS` or `SCALES`.

Checks run headless: 600-cell = 120 vertices, 720 edges; 240-node set = 120 + φ·120; nearest inner–outer links 120 at distance 1/φ; the inspector reports φ between the 600-cell's first two distances (0.618, 1.000). Physics values (αs = 0.3, σ = 0.9 GeV/fm, ħc = 0.1973 GeV·fm) are illustrative Cornell-potential numbers; lattice constants are standard room-temperature values.
