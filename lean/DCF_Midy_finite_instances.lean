/-! DCF G-1 (development, not graded): Midy digit-sum facts, finite instances, core Lean. -/
/-- remainders r_k = 10^k mod p, digits d_k = (10 * r_{k}) / p -/
def digitsOf (p T : Nat) : List Nat :=
  (List.range T).map fun k => (10 * (10^k % p)) / p
def digitSum (p T : Nat) : Nat := (digitsOf p T).foldl (·+·) 0
/-- order of 10 mod p, searched up to p -/
def per (p : Nat) : Nat := ((List.range p).find? fun k => k > 0 && 10^k % p == 1).getD 0
-- p=7: T=6, S=27; p=13: T=6, S=27; p=11: T=2, S=9; p=17: T=16, S=72; p=19: T=18, S=81
theorem m7  : per 7  = 6  ∧ digitSum 7  6  = 27 := by decide
theorem m11 : per 11 = 2  ∧ digitSum 11 2  = 9  := by decide
theorem m13 : per 13 = 6  ∧ digitSum 13 6  = 27 := by decide
theorem m17 : per 17 = 16 ∧ digitSum 17 16 = 72 := by decide
theorem m19 : per 19 = 18 ∧ digitSum 19 18 = 81 := by decide
/-- Midy even-period rule S = 9T/2 for all primes 7<=p<60 with even period (checked by kernel). -/
def primes : List Nat := (List.range 60).filter fun p => p ≥ 7 && (List.range p).all fun d => d < 2 || d ≥ p || p % d != 0
theorem midy_upto60 : primes.all (fun p => per p % 2 == 1 || 2 * digitSum p (per p) == 9 * per p) = true := by decide
