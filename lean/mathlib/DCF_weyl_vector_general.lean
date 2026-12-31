import Mathlib
open Finset

/-! DCF G-1d (development, not graded). Weyl vector of A_{n-1} = GL_n, doubled coordinates
    2ρ_i = n-1-2i (i = 0..n-1).  Then 4|ρ|² = Σ (n-1-2i)² and
    * strange_formula : 3 · Σ_{i<n} (n-1-2i)² = n(n²-1)   (so |ρ|² = n(n²-1)/12)
    * rho_in_root_lattice_iff : (every 2ρ_i is even, i.e. ρ has integer coordinates) ↔ n odd, for n ≥ 1.
    In the repository `constantterm/gln`, Challenge.lean uses the bound (n³-n)/24 = |ρ|²/2. -/

/-- Σ_{i<n} (c-2i)² in closed form (times 3). -/
lemma sum_sq_shift (c : ℤ) (n : ℕ) :
    3 * ∑ i ∈ range n, (c - 2 * (i:ℤ)) ^ 2
      = 3 * n * c ^ 2 - 6 * c * n * (n - 1) + 2 * n * (n - 1) * (2 * n - 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    push_cast
    ring

theorem strange_formula (n : ℕ) :
    3 * ∑ i ∈ range n, ((n:ℤ) - 1 - 2 * (i:ℤ)) ^ 2 = (n:ℤ) * ((n:ℤ) ^ 2 - 1) := by
  rw [sum_sq_shift ((n:ℤ) - 1) n]; ring

theorem rho_in_root_lattice_iff (n : ℕ) (hn : 1 ≤ n) :
    (∀ i ∈ range n, (2:ℤ) ∣ ((n:ℤ) - 1 - 2 * (i:ℤ))) ↔ Odd n := by
  constructor
  · intro h
    have h0 := h 0 (by simp; omega)
    rcases Nat.even_or_odd n with he | ho
    · exfalso
      obtain ⟨k, hk⟩ := he
      obtain ⟨c, hc⟩ := h0
      omega
    · exact ho
  · intro ho i _
    obtain ⟨k, hk⟩ := ho
    exact ⟨(k:ℤ) - i, by omega⟩

lemma sum_lin (c : ℤ) (m : ℕ) :
    ∑ i ∈ range m, (c - 2 * (i:ℤ)) = (m:ℤ) * c - (m:ℤ) * ((m:ℤ) - 1) := by
  induction m with
  | zero => simp
  | succ j ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

/-- the n coordinates of 2ρ sum to 0, so ρ lies in the sum-zero (root) hyperplane. -/
theorem rho_sum_zero (n : ℕ) : ∑ i ∈ range n, ((n:ℤ) - 1 - 2 * (i:ℤ)) = 0 := by
  rw [sum_lin ((n:ℤ) - 1) n]; ring

example : (3:ℤ) * ∑ i ∈ range 3, ((3:ℤ) - 1 - 2 * (i:ℤ)) ^ 2 = 3 * (3 ^ 2 - 1) := by decide

#print axioms strange_formula
#print axioms rho_in_root_lattice_iff
#print axioms rho_sum_zero
