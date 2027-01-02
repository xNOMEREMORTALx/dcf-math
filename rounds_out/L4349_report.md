# L4349: are the A4008 π curiosities rarer than chance?

**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 1 January 2027

**Result: 5 of 5 passed.** Both curiosities are at chance level.

- Frozen and hashed in LEDGER.md (commit 8e0d542) before the harness was run.
- Raw output committed before grading (a5e0a8d).
- Both quality gates passed.
- Not for medical use.

## Question

The A4008 audit found two true facts:

- **B1.** The squares of π's first 82 decimals sum to **2,701** (T₇₃, the Genesis 1:1 value).
- **B2.** The 338th decimals of π, φ and e are **5, 0, 3**, and 503 is a cited gematria count.

Both are true. The question is whether either is *rare*, given how many targets and constants there are to look at.

## Method

- **Digits.** Convention A, computed at 12,000 digits and again at 12,500; the two agree.
- **B1.** For π, e, φ, √2, √3 and √5, I tracked the running sum of squared decimals up to k = 2,000. I counted how many triangular numbers the sum lands on (568 are reachable) and which members of the Genesis 1:1 set {86, 203, 296, 395, 401, 407, 913, 2701} it hits.
- **B1 null.** The same counts for 20,000 sequences of random digits.
- **B2.** For positions k = 1 to 10,000, I read the digits of π, φ and e at position k as a 3-digit number. I counted how often it falls on a frozen 84-number list: every 3-digit string in the A4008 first-occurrence claims, taken mechanically, plus 503.

## Results

| | prediction | result | verdict |
|---|---|---|---|
| Q1 | π's triangular hits within the null (p ≥ 0.01) | 12 hits, null mean 10.6, p = 0.74 | PASS |
| Q2 | the other five constants within the null (p ≥ 0.002 each) | e 11, φ 6, √2 15, √3 10, √5 7; min p = 0.19 | PASS |
| Q3 | Genesis-set hits over 6 constants not excessive (P ≥ 0.01) | 2 hits (π at k = 82, **√2 at k = 83**, both on 2,701); null mean 1.53; P = 0.45 | PASS |
| Q4 | π/φ/e triples on the list at the chance rate (\|z\| < 2.576) | 859 hits, 840 expected, z = +0.68 | PASS |
| Q5 | control: position 338 gives 503 | 503 | PASS |

## What it means

**Both curiosities are true and at chance level.**

- **B1.** A running sum of squared digits grows by 28.5 on average per step, so it lands on any particular number about once in 28.5 tries. With eight Genesis targets and six constants, about 1.5 hits are expected, and 2 were found.
- **√2 also reaches 2,701**, one digit later than π (k = 83). No case for π in particular survives.
- **B2.** The digit triples hit Gary's numbers exactly as often as random triples would.

Both items stay **Tier 1**: true arithmetic that cannot be cited as significant. They are recorded in the retirement register as "chance-level".

## Summary

The sum of squares of π's first 82 decimals (2,701) and the π/φ/e digit triple at position 338 (503) are true but no rarer than chance. √2 also reaches 2,701, at k = 83. All five predictions passed.

## Potential leads for future research

- **[L4349-a √2 ↔ π at 2,701]** This is a descriptive oddity at chance level, not a lead to test. Record it in the curiosities list only.
- **[A4008-Q1 gematria pass]** Next quarantine job: check the Hebrew and Greek word values in the export against a standard letter table.
