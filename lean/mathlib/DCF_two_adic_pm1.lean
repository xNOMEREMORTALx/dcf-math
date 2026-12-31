import Mathlib

/-- E17w core: the only way a prime power can be "mixed" is 2-adic, and the extra
factor q+1 in M = (q^c-1)/(q+1) removes it.
If x = 2k+1 and 2^(e+1) ∣ x^2 - 1 = 4k(k+1), then x ≡ ±1 (mod 2^e). -/
theorem two_adic_pm1 (k e : ℕ) (h : 2 ^ (e + 1) ∣ 4 * (k * (k + 1))) :
    2 ^ e ∣ 2 * k ∨ 2 ^ e ∣ 2 * k + 2 := by
  rcases Nat.eq_zero_or_pos e with rfl | he
  · left; simp
  obtain ⟨e', rfl⟩ : ∃ e', e = e' + 1 := ⟨e - 1, by omega⟩
  have h1 : 2 ^ e' ∣ k * (k + 1) := by
    have : 2 ^ (e' + 1 + 1) = 4 * 2 ^ e' := by ring
    rw [this] at h
    exact Nat.dvd_of_mul_dvd_mul_left (by norm_num) h
  have hc : Nat.Coprime k (k + 1) := by simp
  have hp : IsPrimePow (2 ^ e') ∨ e' = 0 := by
    rcases Nat.eq_zero_or_pos e' with h0 | h0
    · right; exact h0
    · left; exact (Nat.prime_two.isPrimePow).pow h0.ne'
  rcases hp with hp | h0
  · rcases (hc.isPrimePow_dvd_mul hp).mp h1 with h2 | h2
    · left; rw [pow_succ]; rw [mul_comm]; exact Nat.mul_dvd_mul_left 2 h2 |>.trans (by rw [mul_comm]) 
    · right
      have : 2 * k + 2 = 2 * (k + 1) := by ring
      rw [this, pow_succ, mul_comm]; exact Nat.mul_dvd_mul_left 2 h2
  · subst h0
    -- e = 1 : 2 ∣ 2k
    left; simp

/-- E17w, odd part: for an odd prime p, p^e ∣ a(a+2) ⇒ p^e ∣ a or p^e ∣ a+2
(a = x-1).  So odd prime powers are never "mixed". -/
theorem odd_pm1 (p e a : ℕ) (hp : p.Prime) (hodd : p ≠ 2) (h : p ^ e ∣ a * (a + 2)) :
    p ^ e ∣ a ∨ p ^ e ∣ a + 2 := by
  by_cases ha : p ∣ a
  · left
    have hb : ¬ p ∣ a + 2 := by
      intro hb
      have h2 : p ∣ 2 := (Nat.dvd_add_right ha).mp hb
      exact hodd ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp h2)
    have hc : Nat.Coprime (p ^ e) (a + 2) :=
      Nat.Coprime.pow_left e ((Nat.Prime.coprime_iff_not_dvd hp).mpr hb)
    exact hc.dvd_of_dvd_mul_right h
  · right
    have hc : Nat.Coprime (p ^ e) a :=
      Nat.Coprime.pow_left e ((Nat.Prime.coprime_iff_not_dvd hp).mpr ha)
    exact hc.dvd_of_dvd_mul_left h

#print axioms two_adic_pm1
#print axioms odd_pm1
