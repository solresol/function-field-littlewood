module

public import FunctionFieldLittlewood.BorderedRelation
public import FunctionFieldLittlewood.MergeResidual

@[expose] public section

namespace FunctionFieldLittlewood.TargetPreimage
open Matrix BoundaryRelation CorrelatedState Module
open scoped BigOperators

variable {K X : Type*} [Field K] [AddCommGroup X] [Module K X]

/-- For a chosen lift of a normalized moment row, uniqueness after forgetting
the parameters is equivalent to injectivity on each child's row space and
disjointness of the two restricted images. The child spaces may already be
substituted rows, so this makes no uniqueness claim about generator weights. -/
theorem unique_moment_lift_iff {E O : Type*} [AddCommGroup E] [Module K E]
    [AddCommGroup O] [Module K O] (e : E →ₗ[K] Dual K X) (o : O →ₗ[K] Dual K X)
    (a : E) (b : O) :
    (∀ c d, e c + o d = e a + o b → c = a ∧ d = b) ↔
      Function.Injective e ∧ Function.Injective o ∧ Disjoint (LinearMap.range e) (LinearMap.range o) := by
  constructor
  · intro unique
    have kernel (u : E) (v : O) (h : e u + o v = 0) : u = 0 ∧ v = 0 := by
      obtain ⟨hu, hv⟩ := unique (u + a) (v + b) (by simp only [map_add]; calc
        _ = (e u + o v) + (e a + o b) := by abel
        _ = _ := by rw [h, zero_add])
      exact ⟨add_right_cancel (hu.trans (zero_add a).symm), add_right_cancel (hv.trans (zero_add b).symm)⟩
    refine ⟨fun x y h => sub_eq_zero.mp (kernel (x-y) 0 (by simp [h])).1,
      fun x y h => sub_eq_zero.mp (kernel 0 (x-y) (by simp [h])).2, ?_⟩
    rw [Submodule.disjoint_def]
    rintro _ ⟨u, rfl⟩ ⟨v, hv⟩
    rw [(kernel u (-v) (by simp [hv])).1, map_zero]
  · rintro ⟨he, ho, hd⟩ c d h
    have eq : e (c-a) = o (b-d) := by
      rw [map_sub, map_sub, sub_eq_sub_iff_add_eq_add]
      simpa [add_comm] using h
    have hz := Submodule.disjoint_def.mp hd _ (show e (c-a) ∈ LinearMap.range e from ⟨_, rfl⟩)
      (show e (c-a) ∈ LinearMap.range o from ⟨_, eq.symm⟩)
    exact ⟨sub_eq_zero.mp (he (hz.trans (map_zero e).symm)),
      (sub_eq_zero.mp (ho (eq.symm.trans (hz.trans (map_zero o).symm)))).symm⟩

/-- Factor a row vanishing on the two child constraints and the output equation.
The last summand is the multiplier for the prescribed output. -/
private theorem factor_child_rows {Y₀ Y₁ M : Type*}
    [AddCommGroup Y₀] [Module K Y₀] [AddCommGroup Y₁] [Module K Y₁]
    [AddCommGroup M] [Module K M]
    (R₀ : Submodule K Y₀) (R₁ : Submodule K Y₁)
    (m₀ : X →ₗ[K] Y₀) (m₁ : X →ₗ[K] Y₁) (g : X →ₗ[K] M) (f : Dual K X)
    (h : ∀ x, m₀ x ∈ R₀ → m₁ x ∈ R₁ → g x = 0 → f x = 0) :
    ∃ (a : Dual K Y₀) (b : Dual K Y₁) (l : Dual K M),
      a ∈ R₀.dualAnnihilator ∧ b ∈ R₁.dualAnnihilator ∧
      ∀ x, f x = a (m₀ x) + b (m₁ x) + l (g x) := by
  let H := ((R₀.mkQ.comp m₀).prod (R₁.mkQ.comp m₁)).prod g
  have hf : f ∈ (LinearMap.ker H).dualAnnihilator := by
    rw [Submodule.mem_dualAnnihilator]
    intro x hx
    change ((R₀.mkQ (m₀ x), R₁.mkQ (m₁ x)), g x) = 0 at hx
    exact h x ((Submodule.Quotient.mk_eq_zero R₀).mp (congrArg (fun t => t.1.1) hx))
      ((Submodule.Quotient.mk_eq_zero R₁).mp (congrArg (fun t => t.1.2) hx)) (congrArg Prod.snd hx)
  rw [← LinearMap.range_dualMap_eq_dualAnnihilator_ker] at hf
  obtain ⟨ψ, hψ⟩ := hf
  obtain ⟨⟨ab, l⟩, rfl⟩ := (dualProdDualEquivDual K _ _).surjective ψ
  obtain ⟨⟨a, b⟩, rfl⟩ := (dualProdDualEquivDual K _ _).surjective ab
  refine ⟨a.comp R₀.mkQ, b.comp R₁.mkQ, l, ?_, ?_, fun x => (LinearMap.congr_fun hψ x).symm⟩
  · rw [Submodule.mem_dualAnnihilator]
    intro y hy
    change a (Submodule.Quotient.mk y) = 0
    rw [(Submodule.Quotient.mk_eq_zero R₀).mpr hy, map_zero]
  · rw [Submodule.mem_dualAnnihilator]
    intro y hy
    change b (Submodule.Quotient.mk y) = 0
    rw [(Submodule.Quotient.mk_eq_zero R₁).mpr hy, map_zero]

variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- A pair of annihilating rows on the actual parity children. Their external
contribution equals `f`, and their coefficients on the independent inner
even and odd moments match the same output row `L`. -/
def HasMatchedOddRows (a : ℕ → K) (z w : Ω → K) (σ : Ω → Ω) (s m n : ℕ)
    (U V : X →ₗ[K] (Ω → K)) (f : Dual K X) : Prop :=
  ∃ A B C D L : Dual K (Ω → K),
      (∀ u v, relation a z (s + 1) ((m + 1) / 2) (n / 2) u v → A u + B v = 0) ∧
      (∀ u v, relation a z (s + 1) (m / 2) ((n + 1) / 2) u v → C u + D v = 0) ∧
      (∀ x, f x = A (transport z σ 0 *ᵥ U x) + C (transport z σ 1 *ᵥ U x) + L (V x)) ∧
      (∀ e, D e - A (diagonal (fun q => w q * z q ^ s) *ᵥ e) =
        L ((transport z σ 0)ᵀ *ᵥ e)) ∧
      (∀ o, B o - C (diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ o) =
        L ((transport z σ 1)ᵀ *ᵥ o))

/-- Exact dual test on a linear chart of an odd-start Hankel rectangle.
`U` and `V` prescribe its input and output on the same parameter. -/
theorem relation_odd_projected_covectors_iff
    (a : ℕ → K) (z w : Ω → K) (σ : Ω → Ω)
    (he : ∀ j, a (2 * j) = a j) (ho : ∀ j, a (2 * j + 1) = ∑ q, w q * z q ^ j)
    (hσ : ∀ q, z (σ q) = z q ^ 2) (s m n : ℕ)
    (U V : X →ₗ[K] (Ω → K)) (f : Dual K X) :
    (∀ x, relation a z (2 * s + 1) m n (U x) (V x) → f x = 0) ↔
      HasMatchedOddRows a z w σ s m n U V f := by
  rw [relation_odd a z w σ he ho hσ]
  constructor
  · intro hf
    let R₀ := BorderedRelation.space a z (s + 1) ((m + 1) / 2) (n / 2)
    let R₁ := BorderedRelation.space a z (s + 1) (m / 2) ((n + 1) / 2)
    let M := Ω → K
    let p := LinearMap.fst K X (M × M)
    let halves := LinearMap.snd K X (M × M)
    let o := (LinearMap.fst K M M).comp halves
    let e := (LinearMap.snd K M M).comp halves
    let T := transport z σ
    let F := fun j : ℕ => diagonal (fun q => w q * z q ^ j)
    let m₀ := ((T 0).mulVecLin.comp (U.comp p) - (F s).mulVecLin.comp e).prod o
    let m₁ := ((T 1).mulVecLin.comp (U.comp p) - (F (s + 1)).mulVecLin.comp o).prod e
    let g := V.comp p - ((T 1)ᵀ.mulVecLin.comp o + (T 0)ᵀ.mulVecLin.comp e)
    obtain ⟨ab, cd, L, hab, hcd, rows⟩ :=
      factor_child_rows R₀ R₁ m₀ m₁ g (f.comp p) (by
        rintro ⟨x, odd, even⟩ h₀ h₁ hg
        exact hf x ⟨odd, even, h₀, h₁, (sub_eq_zero.mp hg).symm⟩)
    obtain ⟨⟨A, B⟩, rfl⟩ := (dualProdDualEquivDual K M M).surjective ab
    obtain ⟨⟨C, D⟩, rfl⟩ := (dualProdDualEquivDual K M M).surjective cd
    have sum_rows (x : X) (odd even : M) :
        f x = A (T 0 *ᵥ U x - F s *ᵥ even) + B odd +
          (C (T 1 *ᵥ U x - F (s + 1) *ᵥ odd) + D even) +
          L (V x - ((T 1)ᵀ *ᵥ odd + (T 0)ᵀ *ᵥ even)) := rows (x, odd, even)
    rw [Submodule.mem_dualAnnihilator] at hab hcd
    refine ⟨A, B, C, D, L, fun u v h => hab (u, v) h, fun u v h => hcd (u, v) h, ?_, ?_, ?_⟩
    · intro x
      simpa using sum_rows x 0 0
    · intro even
      have h := sum_rows 0 0 even
      simp at h
      change D even - A (F s *ᵥ even) = L ((T 0)ᵀ *ᵥ even)
      linear_combination -h
    · intro odd
      have h := sum_rows 0 odd 0
      simp at h
      change B odd - C (F (s + 1) *ᵥ odd) = L ((T 1)ᵀ *ᵥ odd)
      linear_combination -h
  · rintro ⟨A, B, C, D, L, h₀, h₁, hx, heven, hodd⟩ x h
    rw [hx]
    exact mergeOdd_child_covectors z w σ s _ _ A B C D L h₀ h₁ heven hodd h

/-- A point outside the projected common-split relation has a normalized
matched-row certificate. `W` can be the preimage of the wide child under its
boundary map. Only the external matching equation is restricted to `W`. -/
theorem no_odd_query_lift_iff_matched_separator {Y : Type*} [AddCommGroup Y] [Module K Y]
    (a : ℕ → K) (z w : Ω → K) (σ : Ω → Ω)
    (he : ∀ j, a (2 * j) = a j) (ho : ∀ j, a (2 * j + 1) = ∑ q, w q * z q ^ j)
    (hσ : ∀ q, z (σ q) = z q ^ 2) (s m n : ℕ)
    (U V : X →ₗ[K] (Ω → K)) (W : Submodule K X) (P : X →ₗ[K] Y) (q : Y) :
    (¬ ∃ x ∈ W, relation a z (2 * s + 1) m n (U x) (V x) ∧ P x = q) ↔
      ∃ l : Dual K Y, l q = 1 ∧ HasMatchedOddRows a z w σ s m n
        (U.comp W.subtype) (V.comp W.subtype) ((l.comp P).comp W.subtype) := by
  let allowed := (W ⊓ (BorderedRelation.space a z (2 * s + 1) m n).comap (U.prod V)).map P
  have lift (y : Y) : y ∈ allowed ↔
      ∃ x ∈ W, relation a z (2 * s + 1) m n (U x) (V x) ∧ P x = y :=
    ⟨fun ⟨x, ⟨hw, hr⟩, hp⟩ => ⟨x, hw, hr, hp⟩, fun ⟨x, hw, hr, hp⟩ => ⟨x, ⟨hw, hr⟩, hp⟩⟩
  have matchRows := relation_odd_projected_covectors_iff a z w σ he ho hσ s m n
    (U.comp W.subtype) (V.comp W.subtype)
  constructor
  · intro hq
    have hn : allowed.mkQ q ≠ 0 :=
      fun hz => hq ((lift q).mp ((Submodule.Quotient.mk_eq_zero allowed).mp hz))
    obtain ⟨l, hl⟩ := Projective.exists_dual_eq_one K hn
    refine ⟨l.comp allowed.mkQ, hl, (matchRows _).mp ?_⟩
    intro x hx
    have hp := (lift (P x)).mpr ⟨x, x.property, hx, rfl⟩
    change l (Submodule.Quotient.mk (P x)) = 0
    rw [(Submodule.Quotient.mk_eq_zero allowed).mpr hp, map_zero]
  · rintro ⟨l, hl, rows⟩ ⟨x, hw, hr, rfl⟩
    have hz : l (P x) = 0 := (matchRows _).mpr rows ⟨x, hw⟩ hr
    exact zero_ne_one (hz.symm.trans hl)

end FunctionFieldLittlewood.TargetPreimage
