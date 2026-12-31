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

/-- sanity: q = 10, n = 11, c = 2 (period of 1/11 = .0909…, blocks of one digit): S = 0 - 9 = -9, T = 1 - 10 = -9 -/
example : (11:ℤ) * ∑ k ∈ range 2, (-1:ℤ)^k * Bq 10 11 k = (∑ k ∈ range 2, (-1:ℤ)^k * rq 10 11 k) * (10 + 1) := by decide

#print axioms alt_block_identity
#print axioms alt_S_zero_iff
#print axioms T_zero_two_odd_periods
#print axioms S_zero_two_odd_periods
