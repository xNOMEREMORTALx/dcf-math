import Mathlib
open Finset

/-! DCF G-1f (development, not graded). L4189 identity, general proof.
    q = b^a (block base), r_k = q^k mod n (= b^(a k) mod n), B_k = q·r_k / n (the k-th a-digit block of 1/n in base b).
    S = Σ_{k<c} (-1)^k B_k,  T = Σ_{k<c} (-1)^k r_k.
    Theorem `alt_block_identity`: for 1 < n, c even and q^c ≡ 1 (mod n):  n·S = T·(q+1).
    Corollary `alt_S_zero_iff`: S = 0 ↔ T = 0. -/

def rq (q n k : ℕ) : ℕ := q ^ k % n
def Bq (q n k : ℕ) : ℕ := q * rq q n k / n

lemma rq_succ (q n k : ℕ) : rq q n (k+1) = q * rq q n k % n := by
  unfold rq; rw [pow_succ, mul_comm (q^k) q, Nat.mul_mod q (q^k) n, Nat.mul_mod q (q^k % n) n, Nat.mod_mod]

lemma step_int (q n k : ℕ) :
    ((q:ℤ) * rq q n k) = n * Bq q n k + rq q n (k+1) := by
  rw [rq_succ]; unfold Bq
  have := Nat.div_add_mod (q * rq q n k) n
  exact_mod_cast this.symm

/-- telescoping of the alternating remainder sums -/
lemma tele (q n m : ℕ) :
    ∑ k ∈ range m, (-1:ℤ)^k * rq q n (k+1) + ∑ k ∈ range m, (-1:ℤ)^k * rq q n k
      = (rq q n 0 : ℤ) - (-1:ℤ)^m * rq q n m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    have : ∑ k ∈ range m, (-1:ℤ)^k * rq q n (k+1) + (-1:ℤ)^m * rq q n (m+1)
        + (∑ k ∈ range m, (-1:ℤ)^k * rq q n k + (-1:ℤ)^m * rq q n m)
        = (∑ k ∈ range m, (-1:ℤ)^k * rq q n (k+1) + ∑ k ∈ range m, (-1:ℤ)^k * rq q n k)
          + (-1:ℤ)^m * rq q n (m+1) + (-1:ℤ)^m * rq q n m := by ring
    rw [this, ih]; rw [pow_succ]; ring

theorem alt_block_identity (q n c : ℕ) (hn : 1 < n) (hc : Even c) (h : rq q n c = 1) :
    (n:ℤ) * ∑ k ∈ range c, (-1:ℤ)^k * Bq q n k
      = (∑ k ∈ range c, (-1:ℤ)^k * rq q n k) * (q + 1) := by
  have h0 : rq q n 0 = 1 := by unfold rq; simp [Nat.mod_eq_of_lt hn]
  have ht := tele q n c
  rw [h0, h, hc.neg_one_pow] at ht
  have hU : ∑ k ∈ range c, (-1:ℤ)^k * rq q n (k+1) = - ∑ k ∈ range c, (-1:ℤ)^k * rq q n k := by
    push_cast at ht; linarith
  have : (n:ℤ) * ∑ k ∈ range c, (-1:ℤ)^k * Bq q n k
      = ∑ k ∈ range c, (-1:ℤ)^k * (q * rq q n k) - ∑ k ∈ range c, (-1:ℤ)^k * rq q n (k+1) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    have := step_int q n k
    linarith [this, show (-1:ℤ)^k * (q * rq q n k) = (-1:ℤ)^k * (n * Bq q n k + rq q n (k+1)) by rw [this]]
  rw [this, hU]
  have : ∑ k ∈ range c, (-1:ℤ)^k * (q * rq q n k) = q * ∑ k ∈ range c, (-1:ℤ)^k * rq q n k := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun k _ => by ring)
  rw [this]; ring

theorem alt_S_zero_iff (q n c : ℕ) (hn : 1 < n) (hc : Even c) (h : rq q n c = 1) :
    ∑ k ∈ range c, (-1:ℤ)^k * Bq q n k = 0 ↔ ∑ k ∈ range c, (-1:ℤ)^k * rq q n k = 0 := by
  have key := alt_block_identity q n c hn hc h
  have hn0 : (n:ℤ) ≠ 0 := by positivity
  have hq : ((q:ℤ) + 1) ≠ 0 := by positivity
  constructor
  · intro hS; rw [hS] at key; simp at key
    rcases key with h1 | h1
    · exact h1
    · exact absurd h1 hq
  · intro hT; rw [hT] at key; simp at key
    rcases key with h1 | h1
    · exact absurd (by exact_mod_cast h1) (by omega : n ≠ 0)
    · exact h1

/-- E17f: if the period m is odd, then over two periods (c = 2m, even) T = 0, hence S = 0. -/
lemma rq_periodic (q n m k : ℕ) (hm : rq q n m = 1) (hn : 1 < n) : rq q n (k + m) = rq q n k := by
  unfold rq at *
  rw [pow_add, Nat.mul_mod, hm]; simp [Nat.mod_mod]

theorem T_zero_two_odd_periods (q n m : ℕ) (hn : 1 < n) (hm : rq q n m = 1) (hodd : Odd m) :
    ∑ k ∈ range (2 * m), (-1:ℤ)^k * rq q n k = 0 := by
  rw [two_mul, Finset.sum_range_add]
  have : ∀ x ∈ range m, (-1:ℤ)^(m + x) * rq q n (m + x) = -((-1:ℤ)^x * rq q n x) := by
    intro x _
    rw [add_comm m x, rq_periodic q n m x hm hn, add_comm x m, pow_add, hodd.neg_one_pow]; ring
  rw [Finset.sum_congr rfl this, Finset.sum_neg_distrib]; ring

theorem S_zero_two_odd_periods (q n m : ℕ) (hn : 1 < n) (hm : rq q n m = 1) (hodd : Odd m) :
    ∑ k ∈ range (2 * m), (-1:ℤ)^k * Bq q n k = 0 := by
  have hc : Even (2 * m) := ⟨m, by ring⟩
  have h2 : rq q n (2 * m) = 1 := by
    have := rq_periodic q n m m hm hn
    rw [two_mul]; rw [this]; exact hm
  exact (alt_S_zero_iff q n (2 * m) hn hc h2).mpr (T_zero_two_odd_periods q n m hn hm hodd)

/-- E17n: pairing divisibility.  If c = 2h and m ∣ n with q^h ≡ (-1)^(h+1) (mod m) then m ∣ T.
    (h even: q^h ≡ -1, the complementary factor d;  h odd: q^h ≡ +1, the cofactor e.) -/
theorem T_dvd_of_half (q n h m : ℕ) (hmn : m ∣ n)
    (hq : ((q:ℤ) ^ h) ≡ (-1) ^ (h + 1) [ZMOD m]) :
    (m:ℤ) ∣ ∑ k ∈ range (2 * h), (-1:ℤ)^k * rq q n k := by
  have hcast : ∀ k, ((rq q n k : ℕ) : ℤ) ≡ (q:ℤ)^k [ZMOD m] := by
    intro k
    unfold rq
    have h1 : ((q ^ k % n : ℕ) : ℤ) = ((q^k : ℕ) : ℤ) % (n:ℤ) := by push_cast; rfl
    rw [h1]
    have : ((q^k : ℕ) : ℤ) % (n:ℤ) ≡ ((q^k : ℕ) : ℤ) [ZMOD m] := by
      show ((q^k : ℕ) : ℤ) % (n:ℤ) % (m:ℤ) = ((q^k : ℕ) : ℤ) % (m:ℤ)
      exact Int.emod_emod_of_dvd _ (Int.natCast_dvd_natCast.mpr hmn)
    simpa using this
  rw [two_mul, Finset.sum_range_add]
  have key : ∀ k ∈ range h, (-1:ℤ)^k * rq q n k + (-1:ℤ)^(h + k) * rq q n (h + k)
      = (-1:ℤ)^k * ((rq q n k : ℤ) + (-1:ℤ)^h * (rq q n (h + k) : ℤ)) := by
    intro k _; rw [pow_add]; ring
  rw [← Finset.sum_add_distrib, Finset.sum_congr rfl key]
  apply Finset.dvd_sum
  intro k _
  apply Dvd.dvd.mul_left
  have h2 : ((rq q n (h + k) : ℕ) : ℤ) ≡ (-1) ^ (h + 1) * (rq q n k : ℤ) [ZMOD m] := by
    refine (hcast (h + k)).trans ?_
    rw [pow_add]
    exact (hq.mul_right _).trans ((Int.ModEq.refl _).mul_left _ |>.trans ((hcast k).symm.mul_left _))
  have h3 : (-1:ℤ)^h * ((rq q n (h + k) : ℕ) : ℤ) ≡ (-1)^h * ((-1) ^ (h + 1) * (rq q n k : ℤ)) [ZMOD m] := h2.mul_left _
  have h4 : (-1:ℤ)^h * ((-1) ^ (h + 1) * (rq q n k : ℤ)) = -(rq q n k : ℤ) := by
    rw [← mul_assoc, ← pow_add]
    have : (-1:ℤ)^(h + (h+1)) = -1 := by
      rw [show h + (h+1) = 2*h+1 by ring, pow_succ, pow_mul]; simp
    rw [this]; ring
  rw [h4] at h3
  have h5 : ((rq q n k : ℤ) + (-1:ℤ)^h * (rq q n (h + k) : ℤ)) ≡ (rq q n k : ℤ) + (-(rq q n k : ℤ)) [ZMOD m] :=
    (Int.ModEq.refl _).add h3
  simpa using (Int.modEq_zero_iff_dvd.mp (by simpa using h5))

/-- sanity: q = 10, n = 11, c = 2 (period of 1/11 = .0909…, blocks of one digit): S = 0 - 9 = -9, T = 1 - 10 = -9 -/
example : (11:ℤ) * ∑ k ∈ range 2, (-1:ℤ)^k * Bq 10 11 k = (∑ k ∈ range 2, (-1:ℤ)^k * rq 10 11 k) * (10 + 1) := by decide

#print axioms alt_block_identity
#print axioms alt_S_zero_iff
#print axioms T_zero_two_odd_periods
#print axioms S_zero_two_odd_periods
#print axioms T_dvd_of_half
