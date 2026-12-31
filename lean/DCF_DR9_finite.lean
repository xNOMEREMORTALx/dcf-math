/-! DCF G-1b (development, not graded): digital root of the one-period digit sum S_p of 1/p equals 9
    (S_p > 0 and 9 ∣ S_p) for every prime 7 ≤ p < 400, odd and even period alike.
    Finite instance, core Lean, kernel-checked by `decide`. Long division, no exponentiation. -/
/-- one long-division step: remainder r gives digit (10r)/p and next remainder (10r)%p -/
def step (p r : Nat) : Nat × Nat := ((10 * r) / p, (10 * r) % p)
/-- (digit sum, period) over one period starting from remainder 1; fuel bounds the loop at p steps -/
def run (p : Nat) : Nat → Nat → Nat → Nat × Nat
  | 0, _, s => (s, 0)
  | fuel+1, r, s =>
      let (d, r') := step p r
      if r' == 1 then (s + d, p - fuel) else run p fuel r' (s + d)
def sp (p : Nat) : Nat × Nat := run p p 1 0
def isPrime (p : Nat) : Bool := p ≥ 2 && (List.range p).all fun d => d < 2 || p % d != 0
def primesFrom7 (N : Nat) : List Nat := (List.range N).filter fun p => p ≥ 7 && isPrime p

set_option maxRecDepth 100000 in
theorem dr9_upto400 :
    (primesFrom7 400).all (fun p => (sp p).1 > 0 && (sp p).1 % 9 == 0) = true := by decide

set_option maxRecDepth 100000 in
theorem periods_known : sp 7 = (27, 6) ∧ sp 37 = (9, 3) ∧ sp 163 = (360, 81) := by decide
