# 45 — E17bb/E17bc: bootstrap over n, and a fresh 10⁶ complementary fraction
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · DEVELOPMENT, not graded, no record entry*

Script `tools/dcf_E17bb_bootstrap_over_n.py`. Per-n counters, then 1,000 bootstrap resamples **of whole n** (1,500 n per range). The two earlier ranges reuse the L4389 and L4393 samples (already seen); the 10⁶ range is a fresh sample (n in 1,000,000–1,019,999, seed 20270110).

| range | non-square share | square share | overall | complementary fraction |
|---|---|---|---|---|
| 2·10⁵ | 0.2007 (sd 0.0084) | 0.1317 (0.0093) | 0.1684 (0.0074) | 0.1838 (0.0112) |
| 10⁶ (fresh) | 0.1737 (0.0088) | 0.1039 (0.0091) | 0.1402 (0.0078) | 0.1748 (0.0117) |
| 2·10⁶ | 0.1613 (0.0079) | 0.1000 (0.0086) | 0.1314 (0.0072) | 0.1560 (0.0105) |

## Findings
1. **True sampling error is about 0.008–0.009 per share, roughly three times the binomial value (0.003)**, because all cases from one n move together. The 95% interval is about ±0.016.
2. **The L4389 square-share miss (0.1317 vs band floor 0.135) was within this noise**: 0.003 below the band is a third of an sd. Conclusion from note 44 that "squares fall faster" is therefore weaker than stated there: the square and non-square curves differ by a fairly constant ~0.06–0.07 in these three ranges (0.069, 0.070, 0.061), each difference within noise of the others.
3. **The fresh 10⁶ complementary fraction is 0.1748, not 0.123.** The earlier 0.123 (note 42) is not reproduced; I did not re-trace why (different sampling, smaller sample or a different case set). The fraction now reads 0.184 → 0.175 → 0.156 over 2·10⁵ → 10⁶ → 2·10⁶: a possible slow decline, but consecutive points are within one sd of each other; 2·10⁵ vs 2·10⁶ differ by 0.028, about 1.8 combined sd.
4. Overall share 0.168 → 0.140 → 0.131: the 2·10⁵ vs 2·10⁶ difference is 0.037, about 3.6 combined sd, so the decline itself is real; the structure within it (which class, which family) is mostly below resolution at 1,500 n.
5. Consequence for note 42's "58% of the drop from the complementary c ≡ 0 mod 4 family": that figure used the same sampling and should be treated as ±large until redone with bootstrap intervals.

## Summary
Bootstrapping over whole n shows the per-share error is ~0.009 (about 3× the case-level estimate). The overall decline from 2·10⁵ to 2·10⁶ survives (≈3.6 sd), but the square-vs-non-square difference in rates, and the earlier complementary-fraction trend, are within noise. A fresh 10⁶ sample gives a complementary fraction of 0.175, contradicting the earlier 0.123.

## Potential leads for future research
- **[E17be Redo note 42 with intervals]** family shares with bootstrap over n, larger samples (4,000+ n) so the 58% attribution has an error bar.
- **[E17bf Why 0.123]** re-trace the note 42 figure (`dcf_E17at_*.py` sampling) to find what differed from this fresh sample.
- **[E17bg Graded round design]** pre-register bands at ±2 sd (≈±0.017) using this error, rather than ±0.015 around a point fit.
- **[E17az]** the square/non-square difference is near constant (~0.065); test that directly rather than two separate declines.
