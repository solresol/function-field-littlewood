module

public import FunctionFieldLittlewood.EvenShortWindow

@[expose] public section

namespace FunctionFieldLittlewood.AxisImpulse
open Polynomial WindowMoments

variable {K : Type*} [Field K]

/-- At shift m the last retained row is one and the preceding rows are zero. -/
def IsImpulse (a : ℕ → K) (N m k : ℕ) (D : K[X]) : Prop :=
  D.natDegree ≤ 2 * k + 1 ∧ (X ^ N - 1) ∣ D ∧
    ∀ j, 1 ≤ j → j ≤ 2 * k → filt D a (m + j) = if j = 2 * k then 1 else 0

private theorem filt_sub (P Q : K[X]) (a : ℕ → K) (j : ℕ) :
    filt (P - Q) a j = filt P a j - filt Q a j := by
  apply eq_sub_iff_add_eq.mpr
  rw [← filt_add, sub_add_cancel]

private theorem filt_C_mul (c : K) (P : K[X]) (a : ℕ → K) (j : ℕ) :
    filt (C c * P) a j = c * filt P a j := by
  rw [filt_mul, ← monomial_zero_left, filt_monomial, Nat.add_zero]

theorem filt_root_factor (z : K) (P : K[X]) (a : ℕ → K) (j : ℕ) :
    filt ((X - C z) * P) a j = filt P a (j + 1) - z * filt P a j := by
  rw [sub_mul, filt_sub, filt_C_mul, filt_mul, ← monomial_one_one_eq_X, filt_monomial, one_mul]

theorem even_impulse_unique {p r l : ℕ} [Fact p.Prime] (hp : 2 < p)
    (horder : p - 1 = 2 * 2 ^ r * (2 * l + 1)) (m k : ℕ) (D E : (ZMod p)[X])
    (hD : IsImpulse (laiSprangStream p (r + 1)) (2 * 2 ^ r) (2 * m) k D)
    (hE : IsImpulse (laiSprangStream p (r + 1)) (2 * 2 ^ r) (2 * m) k E) : D = E := by
  apply sub_eq_zero.mp
  apply EvenShortWindow.stream_even_short_window hp horder _ (dvd_sub hD.2.1 hE.2.1) m k
    (by simpa using natDegree_sub_le_of_le hD.1 hE.1)
  intro j hj hjk
  rw [filt_sub, hD.2.2 j hj hjk, hE.2.2 j hj hjk, sub_self]

/-- Every feasible root produces the same impulse. The divisibility hypothesis
says that multiplying by X-z kills all N root moments of the preimage P. -/
theorem even_root_impulse {p r l : ℕ} [Fact p.Prime] (hp : 2 < p)
    (horder : p - 1 = 2 * 2 ^ r * (2 * l + 1)) (m k : ℕ) (z : ZMod p)
    (P : (ZMod p)[X]) (hP : P ≠ 0) (hdeg : P.natDegree ≤ 2 * k)
    (hbin : (X ^ (2 * 2 ^ r) - 1) ∣ (X - C z) * P)
    (hrows : ∀ j, 1 ≤ j → j ≤ 2 * k → filt P (laiSprangStream p (r + 1)) (2 * m + j) = 0) :
    let a := laiSprangStream p (r + 1)
    let ρ := filt P a (2 * m + 2 * k + 1)
    ρ ≠ 0 ∧ IsImpulse a (2 * 2 ^ r) (2 * m) k (C ρ⁻¹ * ((X - C z) * P)) := by
  intro a ρ
  let R := (X - C z) * P
  have hR : R.natDegree ≤ 2 * k + 1 := by
    exact natDegree_mul_le.trans (by rw [natDegree_X_sub_C]; omega)
  have step (j : ℕ) (hj : 1 ≤ j) (hjk : j ≤ 2 * k) :
      filt R a (2 * m + j) = if j = 2 * k then ρ else 0 := by
    rw [show R = (X - C z) * P from rfl, filt_root_factor, hrows j hj hjk, mul_zero, sub_zero]
    split_ifs with he
    · rw [he]
    · rw [Nat.add_assoc]
      exact hrows (j + 1) (by omega) (by omega)
  have hρ : ρ ≠ 0 := by
    intro hz
    have he := EvenShortWindow.stream_even_short_window hp horder R hbin m k hR
      (fun j hj hjk => by simpa [hz] using step j hj hjk)
    exact mul_ne_zero (X_sub_C_ne_zero z) hP he
  refine ⟨hρ, natDegree_mul_le.trans (by simpa using hR), dvd_mul_of_dvd_right hbin _, ?_⟩
  intro j hj hjk
  rw [filt_C_mul, step j hj hjk]
  split_ifs <;> simp [hρ]

/-- In a nonempty impulse window, division by any root factor leaves a
geometric sequence of retained rows. One row tests all of them; when they
vanish, the very next quotient row is one. -/
theorem quotient_rows_iff (a : ℕ → K) (N m k : ℕ) (hk : 0 < k) (z : K)
    (D Q : K[X]) (hD : IsImpulse a N m k D) (hQ : D = (X - C z) * Q) :
    ((∀ j, 1 ≤ j → j ≤ 2 * k → filt Q a (m + j) = 0) ∧
      filt Q a (m + 2 * k + 1) = 1) ↔ filt Q a (m + 1) = 0 := by
  constructor
  · intro h
    exact h.1 1 le_rfl (by omega)
  · intro hfirst
    have step (j : ℕ) (hj : 1 ≤ j) (hjk : j ≤ 2 * k) := hD.2.2 j hj hjk
    simp only [hQ, filt_root_factor] at step
    have rows (j : ℕ) (hj : 1 ≤ j) (hjk : j ≤ 2 * k) : filt Q a (m + j) = 0 := by
      induction j with
      | zero => omega
      | succ j ih =>
        by_cases hj0 : j = 0
        · simpa [hj0] using hfirst
        · have h := step j (by omega) (by omega)
          simpa [show j ≠ 2 * k by omega, ih (by omega) (by omega), Nat.add_assoc] using h
    refine ⟨rows, ?_⟩
    simpa [rows (2 * k) (by omega) le_rfl] using step (2 * k) (by omega) le_rfl

/-- Given the impulse, a single filter value decides the complete unit-moment
query at each root. A zero test guarantees the quotient can be normalized. -/
theorem even_axis_iff_first_row {p r l : ℕ} [Fact p.Prime] (hp : 2 < p)
    (horder : p - 1 = 2 * 2 ^ r * (2 * l + 1))
    (z : Fin (2 * 2 ^ r) → ZMod p) (hi : Function.Injective z)
    (hz : ∀ i, z i ^ (2 * 2 ^ r) = 1) (m k : ℕ) (hk : 0 < k)
    (i : Fin (2 * 2 ^ r)) (D Q : (ZMod p)[X])
    (hD : IsImpulse (laiSprangStream p (r + 1)) (2 * 2 ^ r) (2 * m) k D)
    (hQ : D = (X - C (z i)) * Q) :
    let a := laiSprangStream p (r + 1)
    (∃ P : (ZMod p)[X], P.natDegree ≤ 2 * k ∧
      (∀ j, P.eval (z j) = if j = i then 1 else 0) ∧
      ∀ j, 1 ≤ j → j ≤ 2 * k → filt P a (2 * m + j) = 0) ↔
      filt Q a (2 * m + 1) = 0 := by
  intro a
  have divides (P : (ZMod p)[X]) (he : ∀ j, P.eval (z j) = 0) :
      (X ^ (2 * 2 ^ r) - 1) ∣ P := by
    rw [← TerminalDetection.unity_root_product (by positivity) z hi hz]
    apply Finset.prod_dvd_of_coprime
    · intro b _ c _ hbc
      exact pairwise_coprime_X_sub_C hi hbc
    · exact fun j _ => dvd_iff_isRoot.mpr (he j)
  constructor
  · rintro ⟨P, hd, he, hrows⟩
    have hP : P ≠ 0 := by
      intro h
      simpa [h] using he i
    have hbin : (X ^ (2 * 2 ^ r) - 1) ∣ (X - C (z i)) * P := by
      apply divides
      intro j
      by_cases h : j = i <;> simp [he, h]
    let ρ := filt P a (2 * m + 2 * k + 1)
    have h := (even_root_impulse hp horder m k (z i) P hP hd hbin hrows).2
    have heq := even_impulse_unique hp horder m k _ D h hD
    have eqQ : Q = C ρ⁻¹ * P := by
      apply mul_left_cancel₀ (X_sub_C_ne_zero (z i))
      calc
        _ = D := hQ.symm
        _ = C ρ⁻¹ * ((X - C (z i)) * P) := heq.symm
        _ = _ := by ring
    rw [eqQ, filt_C_mul, hrows 1 le_rfl (by omega), mul_zero]
  · intro first
    obtain ⟨rows, lastRow⟩ := (quotient_rows_iff a _ _ k hk _ D Q hD hQ).mpr first
    have hnQ : Q ≠ 0 := by
      intro h
      simp [h, filt] at lastRow
    have hdQ : Q.natDegree ≤ 2 * k := by
      have h := hD.1
      rw [hQ, natDegree_mul (X_sub_C_ne_zero _) hnQ, natDegree_X_sub_C] at h
      omega
    have other (j : Fin (2 * 2 ^ r)) (hji : j ≠ i) : Q.eval (z j) = 0 := by
      obtain ⟨S, hs⟩ := hD.2.1
      have h := congrArg (Polynomial.eval (z j)) (hQ.symm.trans hs)
      simpa [hz, sub_ne_zero.mpr (hi.ne hji)] using h
    have unit : Q.eval (z i) ≠ 0 := by
      intro hzero
      have hb := divides Q (fun j => by
        by_cases h : j = i
        · simpa [h] using hzero
        · exact other j h)
      exact hnQ (EvenShortWindow.stream_even_short_window hp horder Q hb m k (by omega) rows)
    refine ⟨C (Q.eval (z i))⁻¹ * Q, natDegree_mul_le.trans (by simpa using hdQ), ?_, ?_⟩
    · intro j
      by_cases h : j = i
      · simp [h, unit]
      · simp [h, other j h]
    · intro j hj hjk
      rw [filt_C_mul, rows j hj hjk, mul_zero]

end FunctionFieldLittlewood.AxisImpulse
