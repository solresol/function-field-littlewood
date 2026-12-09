module

public import FunctionFieldLittlewood.EvenShift
public import FunctionFieldLittlewood.BorderedRelation

@[expose] public section

namespace FunctionFieldLittlewood.ParityAdjoint
open Matrix BoundaryRelation BorderedRelation EvenShift
open scoped BigOperators

variable {K Ω : Type*} [Field K] [Fintype Ω] [DecidableEq Ω]

/-- The two rows over root one receive the sum and difference of the forcing
at the roots 1 and -1. Feedback on this coordinate vanishes at zero weight. -/
theorem child_one_forcing (z w : Ω → K) (σ : Ω → Ω)
    (hi : Function.Injective z) (hσ : ∀ i, z (σ i) = z i ^ 2)
    (pos neg : Ω) (hp : z pos = 1) (hn : z neg = -1) (hd : pos ≠ neg)
    (hw : w pos = 0) (s d : ℕ) (α v : Ω → K) :
    (transport z σ d *ᵥ α - diagonal (fun q => w q * z q ^ s) *ᵥ v) pos =
      α pos + (-1 : K) ^ d * α neg := by
  have fiber (i : Ω) : σ i = pos ↔ i = pos ∨ i = neg := by
    constructor
    · intro he
      have hs : z i ^ 2 = 1 := (hσ i).symm.trans (he ▸ hp)
      rcases sq_eq_one_iff.mp hs with h | h
      · exact Or.inl (hi (h.trans hp.symm))
      · exact Or.inr (hi (h.trans hn.symm))
    · rintro (rfl | rfl) <;> apply hi <;> simp [hσ, hp, hn]
  classical
  have split (i : Ω) : transport z σ d pos i * α i =
      (Pi.single pos (α pos) : Ω → K) i + (Pi.single neg ((-1 : K) ^ d * α neg) : Ω → K) i := by
    by_cases h : i = pos
    · subst i; simp [transport, fiber, hp, hd]
    · by_cases h' : i = neg
      · subst i; simp [transport, fiber, hn, h]
      · simp [transport, fiber, h, h']
  simp only [Pi.sub_apply, mulVec_diagonal, hw, zero_mul, sub_zero]
  change (∑ i, transport z σ d pos i * α i) = _
  simp_rw [split, Finset.sum_add_distrib]
  simp

/-- On a feasible positive-root target the signed-root query parametrizes
all actual pairs of child amplitudes. A feasible negative-root query fixes
the parameter; an infeasible one puts no condition on it. -/
theorem child_pair_iff_signed_defect (a : ℕ → K) (z : Ω → K) (t k : ℕ)
    (hn : NoInvisible a z t k) (pos neg : Ω) (x : Fin (k + 1) → K)
    (hx : block a t k (k + 1) *ᵥ x = 0)
    (hv : (evalMatrix z (k + 1))ᵀ *ᵥ x = Pi.single pos 1) (d : K) :
    let ρ := defect a z t k x 0
    (∃ (y : Fin (k + 1) → K) (α : Ω → K), y (Fin.last k) = 1 ∧
      block a t (k + 1) (k + 1) *ᵥ y = evalMatrix z (k + 1) *ᵥ α ∧
      α pos + α neg = ρ + d ∧ α pos - α neg = ρ - d) ↔
    ∀ x', block a t k (k + 1) *ᵥ x' = 0 →
      (evalMatrix z (k + 1))ᵀ *ᵥ x' = Pi.single neg 1 → defect a z t k x' 0 = d := by
  intro ρ
  have fixedPos (y : Fin (k + 1) → K) (α : Ω → K) (h1 : y (Fin.last k) = 1)
      (hy : block a t (k + 1) (k + 1) *ᵥ y = evalMatrix z (k + 1) *ᵥ α) :
      α pos = ρ := by
    simpa [ρ, hv] using (defect_eq_adjoint_pairing a z t k x y 0 α
      (hx.trans (mulVec_zero _).symm) hy h1).symm
  rw [← normalized_adjoint_value_iff a z t k hn]
  constructor
  · rintro ⟨y, α, h1, hy, hsum, _⟩
    rw [fixedPos y α h1 hy] at hsum
    exact ⟨y, α, h1, hy, by simpa using add_left_cancel hsum⟩
  · rintro ⟨y, α, h1, hy, hneg⟩
    simp only [dotProduct_single_one] at hneg
    exact ⟨y, α, h1, hy, by rw [fixedPos y α h1 hy, hneg], by rw [fixedPos y α h1 hy, hneg]⟩

/-- A wide terminal preimage at a repeat has nonzero defect and nonzero last
coefficient. The adjacent large and small squares fail at different stripping depths. -/
theorem repeat_target_wide_nonzero {p r l : ℕ} [Fact p.Prime] (hp : 2 < p)
    (horder : p - 1 = 2 * 2 ^ r * (2 * l + 1))
    (z : Fin (2 * 2 ^ r) → ZMod p) (hi : Function.Injective z)
    (hz : ∀ v : ZMod p, v ^ (2 * 2 ^ r) = 1 ↔ ∃ i, v = z i)
    (b h : ℕ) :
    let a := laiSprangStream p (r + 1)
    let t := 2 * (2 * b) + 1
    let k := 2 * (2 * h + 1)
    ∀ x : Fin (k + 1) → ZMod p,
      block a t k (k + 1) *ᵥ x = 0 →
      (evalMatrix z (k + 1))ᵀ *ᵥ x = TargetPreimage.target z →
      defect a z t k x 0 ≠ 0 ∧ x (Fin.last k) ≠ 0 := by
  intro a t k x hx hv
  constructor
  · intro hd
    apply target_even_odd_size hp horder z hi hz (2 * b) (2 * h + 1)
    exact large_of_defect_zero a z t k x 0 _ (hx.trans (mulVec_zero _).symm) hv hd
  · intro hlast
    have hpad : Fin.snoc (Fin.init x) 0 = x := hlast ▸ Fin.snoc_init_self x
    apply target_even_odd_size hp horder z hi hz b h
    apply (target_even_double hp horder z hi hz (2 * b) (2 * h + 1)).mp
    refine ⟨Fin.init x, ?_, ?_⟩
    · ext i
      have hw := congrFun hx i
      rw [← hpad, block_snoc] at hw
      simpa using hw
    · ext q
      have hm := congrFun hv q
      rw [← hpad, eval_snoc] at hm
      simpa using hm

end FunctionFieldLittlewood.ParityAdjoint
