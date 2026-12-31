import Mathlib

/-! DCF G-1e (development, not graded). L4185 master law, general proof.
    R = repetend integer of 1/n in base b over L digits:  n·R + 1 = b^L  (i.e. b^L ≡ 1 mod n, R = (b^L-1)/n).
    D(x) := Nat.ofDigits x (Nat.digits b R) is the digit polynomial evaluated at x, so D(b) = R.
    master_law : if b^L ≡ 1 (mod m), gcd(m,n) = 1 and b ≡ x (mod m) then m ∣ D(x).
    Corollaries: alternating digit sum divisible by b+1 (x = -1);  b^a+1 | alternating block sum is the L4181 case. -/

theorem master_law (b n R L m : ℕ) (hR : n * R + 1 = b ^ L)
    (hord : b ^ L ≡ 1 [MOD m]) (hcop : Nat.Coprime m n) (x : ℤ) (hx : (b:ℤ) ≡ x [ZMOD m]) :
    (m:ℤ) ∣ Nat.ofDigits x (Nat.digits b R) := by
  have h1 : n * R + 1 ≡ 1 [MOD m] := hR ▸ hord
  have h2 : m ∣ n * R := by
    have := (Nat.modEq_iff_dvd' (by omega)).mp h1.symm
    simpa using this
  have h3 : m ∣ R := hcop.dvd_of_dvd_mul_left h2
  have h4 : Nat.ofDigits (b:ℤ) (Nat.digits b R) = (R:ℤ) := by
    rw [← Nat.coe_ofDigits, Nat.ofDigits_digits]
  have h5 := Nat.ofDigits_zmodeq' (b:ℤ) x m hx (Nat.digits b R)
  rw [h4] at h5
  exact (Int.modEq_zero_iff_dvd.mp (h5.symm.trans (Int.modEq_zero_iff_dvd.mpr (by exact_mod_cast h3))))

/-- alternating digit sum of the repetend is divisible by b+1 (L4177), for gcd(b+1, n) = 1 and L even-compatible:
    b^L ≡ 1 (mod b+1) iff L even. -/
theorem alt_digit_sum (b n R L : ℕ) (hR : n * R + 1 = b ^ L) (hL : Even L)
    (hcop : Nat.Coprime (b + 1) n) :
    ((b:ℤ) + 1) ∣ ((Nat.digits b R).map (fun d : ℕ => (d:ℤ))).alternatingSum := by
  have hord : b ^ L ≡ 1 [MOD (b + 1)] := by
    have hb : (b:ℤ) ≡ -1 [ZMOD (b+1 : ℕ)] := by
      rw [Int.modEq_iff_dvd]; push_cast; exact ⟨-1, by ring⟩
    have : ((b:ℤ)) ^ L ≡ (-1) ^ L [ZMOD (b+1 : ℕ)] := hb.pow L
    rw [hL.neg_one_pow] at this
    exact_mod_cast this
  have hb : (b:ℤ) ≡ -1 [ZMOD (b+1 : ℕ)] := by
    rw [Int.modEq_iff_dvd]; push_cast; exact ⟨-1, by ring⟩
  have := master_law b n R L (b+1) hR hord hcop (-1) hb
  rw [Nat.ofDigits_neg_one] at this
  exact_mod_cast this

/-- sanity: 1/7 in base 10, L = 6, R = 142857, n·R + 1 = 7·142857 + 1 = 10^6.  Alternating digit sum 1-4+2-8+5-7 = -11, divisible by 11. -/
example : 7 * 142857 + 1 = 10 ^ 6 := by norm_num
example : ((10:ℤ) + 1) ∣ ((Nat.digits 10 142857).map (fun d : ℕ => (d:ℤ))).alternatingSum := by
  have := alt_digit_sum 10 7 142857 6 (by norm_num) (by decide) (by norm_num)
  exact this

#print axioms master_law
#print axioms alt_digit_sum
