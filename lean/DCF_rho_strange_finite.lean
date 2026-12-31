/-! DCF G-3a (development, not graded): finite kernel-checked instances, core Lean only.
    4|ρ|² for A_{n-1}: Σ_{i<n} (n-1-2i)² and the identity 3·that = n(n²-1). -/
def rho4 (n : Nat) : Int :=
  (List.range n).foldl (fun (acc : Int) (i : Nat) => acc + ((n:Int) - 1 - 2*(i:Int))^2) 0

theorem rho_strange_upto : (List.range 41).all (fun n => 3 * rho4 n == (n:Int) * ((n:Int)^2 - 1)) = true := by decide
