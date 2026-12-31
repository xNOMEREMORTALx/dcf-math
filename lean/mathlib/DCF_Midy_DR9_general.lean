import Mathlib

/-! DCF G-1a / G-1b (development, not graded): GENERAL theorems, Lean 4.34.1 + Mathlib v4.34.1.
    rr p k = 10^k mod p, dd p k = k-th decimal digit of 1/p, SS p T = digit sum over T digits.
    * key_identity : p * S = 9 * (sum of remainders)  whenever 10^T = 1 (mod p)
    * DR9          : S > 0 and 9 | S for every p>1 with 3 ∤ p (so digital root 9), any T>0 with 10^T = 1 (mod p)
    * midy_even    : for prime p, period 2m (10^(2m)=1, 10^m ≠ 1 mod p): S = 9m, i.e. 2S = 9T (Midy). -/

open Finset

/-- remainder sequence and digits of the decimal expansion of 1/p -/
def rr (p k : ℕ) : ℕ := 10 ^ k % p
def dd (p k : ℕ) : ℕ := 10 * rr p k / p
def SS (p T : ℕ) : ℕ := ∑ k ∈ range T, dd p k

lemma rr_succ (p k : ℕ) : rr p (k+1) = 10 * rr p k % p := by
  unfold rr; rw [pow_succ, mul_comm (10^k) 10, Nat.mul_mod 10 (10^k) p, Nat.mul_mod 10 (10^k % p) p, Nat.mod_mod]

lemma key_identity (p T : ℕ) (hp : 1 < p) (hT : rr p T = 1) :
    p * SS p T = 9 * ∑ k ∈ range T, rr p k := by
  have h1 : ∀ k, 10 * rr p k = p * dd p k + rr p (k+1) := by
    intro k
    rw [rr_succ]; unfold dd
    have := Nat.div_add_mod (10 * rr p k) p
    omega
  have h2 : 10 * ∑ k ∈ range T, rr p k = p * SS p T + ∑ k ∈ range T, rr p (k+1) := by
    rw [Finset.mul_sum, SS, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun k _ => h1 k)
  have h3 : ∑ k ∈ range T, rr p (k+1) + rr p 0 = ∑ k ∈ range T, rr p k + rr p T := by
    rw [← Finset.sum_range_succ' (fun k => rr p k) T, Finset.sum_range_succ]
  have h0 : rr p 0 = 1 := by unfold rr; simp [Nat.mod_eq_of_lt hp]
  rw [h0, hT] at h3
  omega

theorem DR9 (p T : ℕ) (hp : 1 < p) (h3 : ¬ 3 ∣ p) (hT0 : 0 < T) (hT : rr p T = 1) :
    0 < SS p T ∧ 9 ∣ SS p T := by
  have key := key_identity p T hp hT
  have hR : 0 < ∑ k ∈ range T, rr p k := by
    have : rr p 0 ≤ ∑ k ∈ range T, rr p k :=
      Finset.single_le_sum (f := fun k => rr p k) (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr hT0)
    have h0 : rr p 0 = 1 := by unfold rr; simp [Nat.mod_eq_of_lt hp]
    omega
  constructor
  · rcases Nat.eq_zero_or_pos (SS p T) with h | h
    · rw [h] at key; omega
    · exact h
  · have hd : 9 ∣ p * SS p T := ⟨_, by rw [key]⟩
    have hc : Nat.Coprime 9 p := by
      have : Nat.Coprime 3 p := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3
      simpa using Nat.Coprime.pow_left 2 this
    exact hc.dvd_of_dvd_mul_left hd

/-- pairing: if a + b = p, 0<a, 0<b, p ∤ 10a, then digit(a)+digit(b)=9 -/
lemma digit_pair (p a b : ℕ) (hp : 0 < p) (hab : a + b = p) (ha : 0 < a) (hb : 0 < b)
    (hnd : ¬ p ∣ 10 * a) : 10 * a / p + 10 * b / p = 9 := by
  have e1 := Nat.div_add_mod (10 * a) p
  have e2 := Nat.div_add_mod (10 * b) p
  set q1 := 10 * a / p
  set q2 := 10 * b / p
  set s1 := 10 * a % p
  set s2 := 10 * b % p
  have hs1 : s1 < p := Nat.mod_lt _ hp
  have hs2 : s2 < p := Nat.mod_lt _ hp
  have hs1pos : 0 < s1 := by
    rcases Nat.eq_zero_or_pos s1 with h | h
    · exact absurd (Nat.dvd_of_mod_eq_zero h) hnd
    · exact h
  have hsum : s1 + s2 = p * (10 - (q1 + q2)) := by
    have : p * (q1 + q2) + (s1 + s2) = 10 * p := by
      have : 10 * a + 10 * b = 10 * p := by rw [← hab]; ring
      nlinarith
    have hle : q1 + q2 ≤ 10 := by
      by_contra h
      have h := not_le.mp h
      have : p * 11 ≤ p * (q1 + q2) := Nat.mul_le_mul_left p h
      nlinarith
    obtain ⟨u, hu⟩ : ∃ u, q1 + q2 + u = 10 := ⟨10 - (q1+q2), by omega⟩
    have : 10 - (q1 + q2) = u := by omega
    rw [this]
    have h10 : 10 * p = p * (q1 + q2) + p * u := by rw [← mul_add]; rw [hu]; ring
    omega
  have hpos : 0 < p * (10 - (q1 + q2)) := by omega
  have hlt : p * (10 - (q1 + q2)) < p * 2 := by omega
  have hu0 : 0 < 10 - (q1 + q2) := Nat.pos_of_mul_pos_left hpos
  have hu1 : 10 - (q1 + q2) < 2 := Nat.lt_of_mul_lt_mul_left hlt
  omega

lemma rr_unit_zero (p : ℕ) (hp : 1 < p) (m : ℕ) (hm : 0 < m) (hT : 10 ^ (2*m) % p = 1) (k : ℕ) :
    0 < 10 ^ k % p := by
  rcases Nat.eq_zero_or_pos (10 ^ k % p) with h | h
  · exfalso
    have hd : p ∣ 10 ^ k := Nat.dvd_of_mod_eq_zero h
    have h1 : p ∣ (10 ^ k) ^ (2*m) := dvd_pow hd (by omega)
    have h2 : (10 ^ k) ^ (2*m) % p = 1 := by
      rw [← pow_mul, mul_comm, pow_mul, Nat.pow_mod, hT]; simp [Nat.mod_eq_of_lt hp]
    have := Nat.mod_eq_zero_of_dvd h1
    omega
  · exact h

lemma pair_sum (p : ℕ) (hp : p.Prime) (m : ℕ) (hm : 0 < m) (hT : 10 ^ (2*m) % p = 1)
    (hh : 10 ^ m % p ≠ 1) (k : ℕ) : 10 ^ k % p + 10 ^ (k + m) % p = p := by
  have hp1 : 1 < p := hp.one_lt
  have : Fact p.Prime := ⟨hp⟩
  have hx2 : ((10:ZMod p)) ^ (2*m) = 1 := by
    have : ((10 ^ (2*m) : ℕ) : ZMod p) = ((1:ℕ) : ZMod p) := by
      rw [← ZMod.natCast_mod, hT]
    simpa using this
  have hx1 : ((10:ZMod p)) ^ m ≠ 1 := by
    intro h
    apply hh
    have : ((10 ^ m : ℕ) : ZMod p) = ((1:ℕ) : ZMod p) := by simpa using h
    rw [ZMod.natCast_eq_natCast_iff'] at this
    simpa [Nat.mod_eq_of_lt hp1] using this
  have hneg : ((10:ZMod p)) ^ m = -1 := by
    have : ((10:ZMod p)) ^ m * (10:ZMod p) ^ m = 1 := by rw [← pow_add, ← two_mul]; exact hx2
    rcases mul_self_eq_one_iff.mp this with h | h
    · exact absurd h hx1
    · exact h
  have hdvd : p ∣ 10 ^ k % p + 10 ^ (k + m) % p := by
    rw [← ZMod.natCast_eq_zero_iff]
    push_cast
    rw [ZMod.natCast_mod, ZMod.natCast_mod]
    push_cast
    rw [pow_add, hneg]; ring
  have h1 := rr_unit_zero p hp1 m hm hT k
  have h2 := rr_unit_zero p hp1 m hm hT (k+m)
  have l1 : 10 ^ k % p < p := Nat.mod_lt _ (by omega)
  have l2 : 10 ^ (k+m) % p < p := Nat.mod_lt _ (by omega)
  obtain ⟨c, hc⟩ := hdvd
  have hc1 : c < 2 := by
    by_contra hcc
    have : p * 2 ≤ p * c := Nat.mul_le_mul_left p (by omega)
    omega
  have hc0 : 0 < c := by
    rcases Nat.eq_zero_or_pos c with h | h
    · rw [h] at hc; omega
    · exact h
  have : c = 1 := by omega
  rw [this] at hc; omega

theorem midy_even (p m : ℕ) (hp : p.Prime) (hm : 0 < m) (hT : rr p (2*m) = 1)
    (hh : rr p m ≠ 1) : SS p (2*m) = 9 * m := by
  have hp1 : 1 < p := hp.one_lt
  have hT' : 10 ^ (2*m) % p = 1 := hT
  have hh' : 10 ^ m % p ≠ 1 := hh
  have hnd : ∀ k, ¬ p ∣ 10 * rr p k := by
    intro k hd
    rcases (Nat.Prime.dvd_mul hp).mp hd with h | h
    · have : p ∣ 10 ^ (2*m) := dvd_pow h (by omega)
      have := Nat.mod_eq_zero_of_dvd this
      omega
    · have h0 : 0 < rr p k := rr_unit_zero p hp1 m hm hT' k
      have hl : rr p k < p := Nat.mod_lt _ (by omega)
      have := Nat.le_of_dvd h0 h
      omega
  have hpair : ∀ k, dd p k + dd p (k + m) = 9 := by
    intro k
    have hs := pair_sum p hp m hm hT' hh' k
    exact digit_pair p (rr p k) (rr p (k+m)) (by omega) hs (rr_unit_zero p hp1 m hm hT' k)
      (rr_unit_zero p hp1 m hm hT' (k+m)) (hnd k)
  unfold SS
  have hpair' : ∀ x, dd p x + dd p (m + x) = 9 := fun x => by rw [add_comm m x]; exact hpair x
  rw [two_mul, Finset.sum_range_add, ← Finset.sum_add_distrib, Finset.sum_congr rfl (fun k _ => hpair' k)]
  simp [mul_comm]

/-- sanity: the definitions reproduce the finite instances checked earlier -/
example : SS 7 6 = 27 ∧ SS 37 3 = 9 ∧ SS 163 81 = 360 := by decide
/-- sanity: the general theorem specialises -/
example : SS 13 6 = 9 * 3 := midy_even 13 3 (by norm_num) (by norm_num) (by decide) (by decide)
example : 0 < SS 163 81 ∧ 9 ∣ SS 163 81 := DR9 163 81 (by norm_num) (by norm_num) (by norm_num) (by decide)

#print axioms key_identity
#print axioms DR9
#print axioms midy_even
