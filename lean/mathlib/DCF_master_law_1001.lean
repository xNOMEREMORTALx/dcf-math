import Mathlib

/-! DCF G-1e/G-1j (development, not graded). L4185 master law, general proof.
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


/-! ## G-1j: the 1001 = 7·11·13 trick, base 10.  10 ≡ 3 (mod 7), 10 ≡ -1 (mod 11), 10 ≡ -3 (mod 13).
    If 6 ∣ L and gcd(1001, n) = 1 then 7, 11, 13 divide the digit polynomial at 3, -1, -3 respectively. -/

theorem trick7 (n R L : ℕ) (hR : n * R + 1 = 10 ^ L) (hL : 6 ∣ L) (hcop : Nat.Coprime 7 n) :
    (7:ℤ) ∣ Nat.ofDigits (3:ℤ) (Nat.digits 10 R) := by
  have : (10:ℕ) ^ L ≡ 1 [MOD 7] := by
    obtain ⟨k, rfl⟩ := hL
    rw [pow_mul]; have : (10:ℕ)^6 ≡ 1 [MOD 7] := by decide
    simpa using this.pow k
  exact_mod_cast master_law 10 n R L 7 hR this hcop 3 (by decide)

theorem trick11 (n R L : ℕ) (hR : n * R + 1 = 10 ^ L) (hL : Even L) (hcop : Nat.Coprime 11 n) :
    (11:ℤ) ∣ Nat.ofDigits (-1:ℤ) (Nat.digits 10 R) := by
  have : (10:ℕ) ^ L ≡ 1 [MOD 11] := by
    obtain ⟨k, rfl⟩ := hL
    rw [← two_mul, pow_mul]; have : (10:ℕ)^2 ≡ 1 [MOD 11] := by decide
    simpa using this.pow k
  exact_mod_cast master_law 10 n R L 11 hR this hcop (-1) (by decide)

theorem trick13 (n R L : ℕ) (hR : n * R + 1 = 10 ^ L) (hL : 6 ∣ L) (hcop : Nat.Coprime 13 n) :
    (13:ℤ) ∣ Nat.ofDigits (-3:ℤ) (Nat.digits 10 R) := by
  have : (10:ℕ) ^ L ≡ 1 [MOD 13] := by
    obtain ⟨k, rfl⟩ := hL
    rw [pow_mul]; have : (10:ℕ)^6 ≡ 1 [MOD 13] := by decide
    simpa using this.pow k
  exact_mod_cast master_law 10 n R L 13 hR this hcop (-3) (by decide)

/-- sanity, 1/17: L = 16 is not a multiple of 6, so use 1/37 (L = 3 not either); use 1/19? L=18: R = 52631578947368421. -/
example : 19 * 52631578947368421 + 1 = 10 ^ 18 := by norm_num
example : (7:ℤ) ∣ Nat.ofDigits (3:ℤ) (Nat.digits 10 52631578947368421) :=
  trick7 19 52631578947368421 18 (by norm_num) (by norm_num) (by norm_num)
example : (13:ℤ) ∣ Nat.ofDigits (-3:ℤ) (Nat.digits 10 52631578947368421) :=
  trick13 19 52631578947368421 18 (by norm_num) (by norm_num) (by norm_num)
example : (11:ℤ) ∣ Nat.ofDigits (-1:ℤ) (Nat.digits 10 52631578947368421) :=
  trick11 19 52631578947368421 18 (by norm_num) (by norm_num) (by norm_num)

#print axioms trick7
#print axioms trick11
#print axioms trick13
