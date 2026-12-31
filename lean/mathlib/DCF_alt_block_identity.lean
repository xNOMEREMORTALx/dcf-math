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

/-- E17o: if 4 ∣ n and q ≡ 3 (mod 4), every term (-1)^k r_k is ≡ 1 (mod 4), so T ≡ c (mod 4).
    In particular c ≡ 2 (mod 4) forces T ≡ 2 (mod 4), hence T ≠ 0 (and so S ≠ 0). -/
theorem T_mod_four (q n c : ℕ) (h4 : 4 ∣ n) (hq : q % 4 = 3) :
    ∑ k ∈ range c, (-1:ℤ)^k * rq q n k ≡ (c:ℤ) [ZMOD 4] := by
  have hterm : ∀ k : ℕ, (-1:ℤ)^k * (rq q n k : ℤ) ≡ 1 [ZMOD 4] := by
    intro k
    have h1 : ((rq q n k : ℕ) : ℤ) ≡ (q:ℤ)^k [ZMOD 4] := by
      unfold rq
      have : ((q ^ k % n : ℕ) : ℤ) = ((q^k : ℕ) : ℤ) % (n:ℤ) := by push_cast; rfl
      rw [this]
      show ((q^k : ℕ) : ℤ) % (n:ℤ) % (4:ℤ) = ((q:ℤ)^k) % (4:ℤ)
      rw [Int.emod_emod_of_dvd _ (by exact_mod_cast h4)]; push_cast; rfl
    have hq' : (q:ℤ) ≡ -1 [ZMOD 4] := by
      show (q:ℤ) % 4 = (-1:ℤ) % 4
      omega
    have h2 : (q:ℤ)^k ≡ (-1)^k [ZMOD 4] := hq'.pow k
    have h3 : (-1:ℤ)^k * (rq q n k : ℤ) ≡ (-1)^k * (-1)^k [ZMOD 4] := (h1.trans h2).mul_left _
    have h4' : (-1:ℤ)^k * (-1)^k = 1 := by rw [← mul_pow]; simp
    rwa [h4'] at h3
  have hsum : ∑ k ∈ range c, (-1:ℤ)^k * rq q n k ≡ ∑ k ∈ range c, (1:ℤ) [ZMOD 4] :=
    Int.ModEq.sum (fun k _ => hterm k)
  simpa using hsum

theorem T_ne_zero_of_c_two_mod_four (q n h : ℕ) (h4 : 4 ∣ n) (hq : q % 4 = 3) (hodd : Odd h) :
    ∑ k ∈ range (2 * h), (-1:ℤ)^k * rq q n k ≠ 0 := by
  intro hz
  have := T_mod_four q n (2 * h) h4 hq
  rw [hz] at this
  obtain ⟨j, hj⟩ := hodd
  have h' : (0:ℤ) ≡ ((2 * h : ℕ) : ℤ) [ZMOD 4] := this
  have := Int.emod_emod_of_dvd
  unfold Int.ModEq at h'
  subst hj
  push_cast at h'
  omega

/-- E17t: general congruence.  If m ∣ n and m ∣ q+1 then T ≡ c (mod m).  (m = 4, q ≡ 3 mod 4 is `T_mod_four`.) -/
theorem T_mod_gcd (q n c m : ℕ) (hmn : m ∣ n) (hmq : m ∣ q + 1) :
    ∑ k ∈ range c, (-1:ℤ)^k * rq q n k ≡ (c:ℤ) [ZMOD m] := by
  have hq' : (q:ℤ) ≡ -1 [ZMOD m] := by
    have : (m:ℤ) ∣ (q:ℤ) + 1 := by exact_mod_cast hmq
    exact (Int.modEq_iff_dvd.mpr (by simpa [sub_neg_eq_add] using this)).symm
  have hterm : ∀ k : ℕ, (-1:ℤ)^k * (rq q n k : ℤ) ≡ 1 [ZMOD m] := by
    intro k
    have h1 : ((rq q n k : ℕ) : ℤ) ≡ (q:ℤ)^k [ZMOD m] := by
      unfold rq
      have : ((q ^ k % n : ℕ) : ℤ) = ((q^k : ℕ) : ℤ) % (n:ℤ) := by push_cast; rfl
      rw [this]
      show ((q^k : ℕ) : ℤ) % (n:ℤ) % (m:ℤ) = ((q:ℤ)^k) % (m:ℤ)
      rw [Int.emod_emod_of_dvd _ (Int.natCast_dvd_natCast.mpr hmn)]; push_cast; rfl
    have h2 : (q:ℤ)^k ≡ (-1)^k [ZMOD m] := hq'.pow k
    have h3 : (-1:ℤ)^k * (rq q n k : ℤ) ≡ (-1)^k * (-1)^k [ZMOD m] := (h1.trans h2).mul_left _
    have h4' : (-1:ℤ)^k * (-1)^k = 1 := by rw [← mul_pow]; simp
    rwa [h4'] at h3
  have hsum : ∑ k ∈ range c, (-1:ℤ)^k * rq q n k ≡ ∑ k ∈ range c, (1:ℤ) [ZMOD m] :=
    Int.ModEq.sum (fun k _ => hterm k)
  simpa using hsum

/-- Necessary condition for vanishing: if T = 0 and m ∣ n, m ∣ q+1, then m ∣ c. -/
theorem T_zero_imp_dvd (q n c m : ℕ) (hmn : m ∣ n) (hmq : m ∣ q + 1)
    (hz : ∑ k ∈ range c, (-1:ℤ)^k * rq q n k = 0) : m ∣ c := by
  have := T_mod_gcd q n c m hmn hmq
  rw [hz] at this
  have h := (Int.modEq_zero_iff_dvd.mp this.symm)
  exact_mod_cast h

/-- E17u: exact congruence.  T ≡ Σ_{k<c} (-q)^k (mod n), and (q+1) · Σ (-q)^k = 1 - (-q)^c. -/
theorem T_modEq_geom (q n c : ℕ) :
    ∑ k ∈ range c, (-1:ℤ)^k * rq q n k ≡ ∑ k ∈ range c, (-(q:ℤ))^k [ZMOD n] := by
  apply Int.ModEq.sum
  intro k _
  have h1 : ((rq q n k : ℕ) : ℤ) ≡ (q:ℤ)^k [ZMOD n] := by
    unfold rq
    have : ((q ^ k % n : ℕ) : ℤ) = ((q^k : ℕ) : ℤ) % (n:ℤ) := by push_cast; rfl
    rw [this]
    exact Int.mod_modEq _ _ |>.trans (by push_cast; exact Int.ModEq.refl _)
  have h2 := h1.mul_left ((-1:ℤ)^k)
  have h3 : (-1:ℤ)^k * (q:ℤ)^k = (-(q:ℤ))^k := by rw [← mul_pow]; simp
  rwa [h3] at h2

theorem geom_neg (q c : ℕ) :
    ((q:ℤ) + 1) * ∑ k ∈ range c, (-(q:ℤ))^k = 1 - (-(q:ℤ))^c := by
  have := geom_sum_mul (-(q:ℤ)) c
  linear_combination (-1 : ℤ) * this

/-- Necessary condition for vanishing (c even): n·(q+1) ∣ q^c - 1. -/
theorem T_zero_imp_n_dvd (q n c : ℕ) (hc : Even c)
    (hz : ∑ k ∈ range c, (-1:ℤ)^k * rq q n k = 0) :
    ((n:ℤ) * ((q:ℤ) + 1)) ∣ (q:ℤ)^c - 1 := by
  have h1 := T_modEq_geom q n c
  rw [hz] at h1
  have h2 : (n:ℤ) ∣ ∑ k ∈ range c, (-(q:ℤ))^k := (Int.modEq_zero_iff_dvd.mp h1.symm)
  obtain ⟨t, ht⟩ := h2
  have h3 := geom_neg q c
  rw [ht, hc.neg_pow] at h3
  refine ⟨-t, ?_⟩
  nlinarith [h3]

/-- sanity: q = 10, n = 11, c = 2 (period of 1/11 = .0909…, blocks of one digit): S = 0 - 9 = -9, T = 1 - 10 = -9 -/
example : (11:ℤ) * ∑ k ∈ range 2, (-1:ℤ)^k * Bq 10 11 k = (∑ k ∈ range 2, (-1:ℤ)^k * rq 10 11 k) * (10 + 1) := by decide

#print axioms alt_block_identity
#print axioms alt_S_zero_iff
#print axioms T_zero_two_odd_periods
#print axioms S_zero_two_odd_periods
#print axioms T_dvd_of_half
#print axioms T_mod_four
#print axioms T_mod_gcd
#print axioms T_zero_imp_dvd
#print axioms T_modEq_geom
#print axioms geom_neg
#print axioms T_zero_imp_n_dvd
#print axioms T_ne_zero_of_c_two_mod_four
