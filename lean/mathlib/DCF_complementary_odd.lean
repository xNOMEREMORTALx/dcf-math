import Mathlib
open Finset

def rq (q n k : ℕ) : ℕ := q ^ k % n

/-- Σ_{k<h} (-1)^k is 0 for even h and 1 for odd h. -/
theorem alt_sum_parity (h : ℕ) :
    ∑ k ∈ range h, (-1:ℤ)^k = if Even h then 0 else 1 := by
  induction h with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih]
    by_cases hm : Even m
    · have : ¬ Even (m+1) := by rw [Nat.even_add_one]; exact not_not.mpr hm
      simp [hm, this, hm.neg_one_pow]
    · have h2 : Even (m+1) := by rw [Nat.even_add_one]; exact hm
      have h3 : Odd m := Nat.not_even_iff_odd.mp hm
      simp [hm, h2, h3.neg_one_pow]

/-- Complementary pairing: if n ∣ q^h+1 (n>1, h>0) then r_k + r_{k+h} = n for every k. -/
theorem pair_sum (q n h k : ℕ) (hn : 1 < n) (hh : 0 < h) (hq : n ∣ q ^ h + 1) :
    rq q n k + rq q n (k + h) = n := by
  unfold rq
  have hc : Nat.Coprime n q := by
    have h1 : Nat.Coprime (q ^ h) (q ^ h + 1) := by simp
    have h2 : Nat.Coprime n (q ^ h) := by
      have := h1.symm
      exact Nat.Coprime.coprime_dvd_left hq this
    exact Nat.Coprime.coprime_dvd_right (dvd_pow_self q hh.ne') h2
  have hdiv : n ∣ q ^ k + q ^ (k + h) := by
    have : q ^ k + q ^ (k + h) = q ^ k * (q ^ h + 1) := by ring
    rw [this]; exact Dvd.dvd.mul_left hq _
  have hmod : (q ^ k % n + q ^ (k + h) % n) % n = 0 := by
    rw [← Nat.add_mod]; exact Nat.mod_eq_zero_of_dvd hdiv
  have ha : q ^ k % n < n := Nat.mod_lt _ (by omega)
  have hb : q ^ (k + h) % n < n := Nat.mod_lt _ (by omega)
  have hne : q ^ k % n ≠ 0 := by
    intro h0
    have : n ∣ q ^ k := Nat.dvd_of_mod_eq_zero h0
    have := Nat.Coprime.eq_one_of_dvd (Nat.Coprime.pow_right k hc) this
    omega
  generalize q ^ k % n = a at *
  generalize q ^ (k + h) % n = b at *
  obtain ⟨d, hd⟩ : ∃ d, a + b = n * d := ⟨(a + b) / n, by
    have := Nat.div_add_mod (a + b) n
    rw [hmod] at this; omega⟩
  have hd1 : d = 1 := by
    rcases Nat.lt_or_ge d 2 with h2 | h2
    · interval_cases d
      · omega
      · rfl
    · nlinarith
  subst hd1
  omega

/-- E17x: for n odd, h odd, n ∣ q^h+1, the alternating block sum over 2h terms is never 0. -/
theorem T_ne_zero_complementary_odd (q n h : ℕ) (hn : 1 < n) (hno : Odd n) (hho : Odd h)
    (hq : n ∣ q ^ h + 1) :
    ∑ k ∈ range (2 * h), (-1:ℤ)^k * (rq q n k : ℤ) ≠ 0 := by
  have hh : 0 < h := hho.pos
  have h2 : 2 * h = h + h := by ring
  rw [h2, sum_range_add]
  have key : ∀ k ∈ range h,
      (-1:ℤ)^k * (rq q n k : ℤ) + (-1:ℤ)^(h + k) * (rq q n (h + k) : ℤ)
        = (-1:ℤ)^k * (2 * (rq q n k : ℤ) - n) := by
    intro k _
    have hp := pair_sum q n h k hn hh hq
    have hp' : (rq q n (h + k) : ℤ) = n - rq q n k := by
      have : (rq q n k : ℤ) + rq q n (k + h) = n := by exact_mod_cast hp
      rw [add_comm h k]; linarith
    rw [hp', pow_add, hho.neg_one_pow]; ring
  rw [← sum_add_distrib, sum_congr rfl key]
  have : ∑ k ∈ range h, (-1:ℤ)^k * (2 * (rq q n k : ℤ) - n)
      = 2 * ∑ k ∈ range h, (-1:ℤ)^k * (rq q n k : ℤ) - n * ∑ k ∈ range h, (-1:ℤ)^k := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]
    apply sum_congr rfl; intro k _; ring
  rw [this, alt_sum_parity]
  have hodd : ¬ Even h := Nat.not_even_iff_odd.mpr hho
  simp only [hodd, ite_false, mul_one]
  intro h0
  obtain ⟨m, hm⟩ := hno
  omega

#print axioms alt_sum_parity
#print axioms pair_sum
#print axioms T_ne_zero_complementary_odd
