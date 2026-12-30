module

public import FunctionFieldLittlewood.TargetPreimage
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Matrix.ToLin
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

@[expose] public section

namespace FunctionFieldLittlewood.TargetPreimage

variable {K Z W V E : Type*} [Field K]
  [AddCommGroup Z] [Module K Z] [AddCommGroup W] [Module K W]
  [AddCommGroup V] [Module K V] [AddCommGroup E] [Module K E]

/-- Eliminate an internal split from a system of stacked boundary equations. -/
noncomputable def residual (U : V →ₗ[K] E) (A : Z →ₗ[K] E) :
    Z →ₗ[K] E ⧸ LinearMap.range U :=
  (LinearMap.range U).mkQ.comp A

theorem residual_eq_iff (U : V →ₗ[K] E) (A : Z →ₗ[K] E) (B : W →ₗ[K] E)
    (z : Z) (w : W) :
    residual U A z = residual U B w ↔ ∃ x, U x = A z - B w := by
  exact Submodule.Quotient.eq (LinearMap.range U)

/-- After earlier siblings restrict the incoming boundary to z + D, a last
sibling can absorb its residual exactly when the residual at z lies in the
image of the reachable directions. The split map U may be singular. -/
theorem affine_sibling_compatibility (U : V →ₗ[K] E) (A : Z →ₗ[K] E)
    (D : Submodule K Z) (z : Z) :
    (∃ d ∈ D, ∃ x, U x = A (z + d)) ↔ residual U A z ∈ D.map (residual U A) := by
  constructor
  · rintro ⟨d, hd, x, hx⟩
    refine ⟨-d, D.neg_mem hd, ?_⟩
    apply Eq.symm
    apply (residual_eq_iff U A A z (-d)).mpr
    exact ⟨x, by simpa using hx⟩
  · rintro ⟨d, hd, he⟩
    obtain ⟨x, hx⟩ := (residual_eq_iff U A A z d).mp he.symm
    exact ⟨-d, D.neg_mem hd, x, by simpa [sub_eq_add_neg] using hx⟩

#print axioms affine_sibling_compatibility

/-- Stack digit compatibility C with the desired primitive projection P.
Subtracting the constraint rank counts exactly the projected directions
that survive the digit, even with redundant split parameters. -/
theorem digit_projection_rank [FiniteDimensional K Z] (C : Z →ₗ[K] E) (P : Z →ₗ[K] W) :
    Module.finrank K (LinearMap.range (C.prod P)) =
      Module.finrank K (LinearMap.range C) +
      Module.finrank K ((LinearMap.ker C).map P) := by
  let F := P.comp (LinearMap.ker C).subtype
  have hr : LinearMap.range F = (LinearMap.ker C).map P := by
    ext w
    constructor
    · rintro ⟨x, rfl⟩
      exact ⟨x, x.property, rfl⟩
    · rintro ⟨x, hx, rfl⟩
      exact ⟨⟨x, hx⟩, rfl⟩
  have hk : (LinearMap.ker F).map (LinearMap.ker C).subtype =
      LinearMap.ker (C.prod P) := by
    ext x
    constructor
    · rintro ⟨y, hy, rfl⟩
      exact LinearMap.mem_ker.mpr (Prod.ext (LinearMap.mem_ker.mp y.property)
        (LinearMap.mem_ker.mp hy))
    · intro hx
      have h := LinearMap.mem_ker.mp hx
      exact ⟨⟨x, LinearMap.mem_ker.mpr (congrArg Prod.fst h)⟩,
        LinearMap.mem_ker.mpr (congrArg Prod.snd h), rfl⟩
  have h := F.finrank_range_add_finrank_ker
  rw [hr, ← Submodule.finrank_map_subtype_eq (LinearMap.ker C), hk] at h
  have h₁ := C.finrank_range_add_finrank_ker
  have h₂ := (C.prod P).finrank_range_add_finrank_ker
  omega

/-- Once a compatible lift z is known, replace the whole incoming affine
space by its projected origin and the surviving directions. P may itself
be the next sibling's quotient residual. -/
theorem digit_affine_image (C : Z →ₗ[K] E) (P : Z →ₗ[K] W)
    (D : Submodule K Z) (z : Z) (w : W) :
    (∃ d ∈ D, C (z + d) = C z ∧ P (z + d) = w) ↔
      w - P z ∈ (D ⊓ LinearMap.ker C).map P := by
  simp only [map_add, add_eq_left, Submodule.mem_map, Submodule.mem_inf,
    LinearMap.mem_ker]
  constructor
  · rintro ⟨d, hd, hc, rfl⟩
    exact ⟨d, ⟨hd, hc⟩, by abel⟩
  · rintro ⟨d, ⟨hd, hc⟩, he⟩
    exact ⟨d, hd, hc, by rw [he]; abel⟩

#print axioms digit_projection_rank
#print axioms digit_affine_image

/-- Propagate one compatible digit into a second sibling with its own
private split. The first split is retained in Z throughout. -/
theorem digit_next_sibling_iff (C : Z →ₗ[K] W) (U : V →ₗ[K] E) (A : Z →ₗ[K] E)
    (D : Submodule K Z) (z : Z) :
    (∃ d ∈ D, C (z + d) = C z ∧ ∃ x, U x = A (z + d)) ↔
      residual U A z ∈ (D ⊓ LinearMap.ker C).map (residual U A) := by
  rw [← affine_sibling_compatibility]
  simp only [map_add, add_eq_left, Submodule.mem_inf, LinearMap.mem_ker, and_assoc]

#print axioms digit_next_sibling_iff

variable {V' E' : Type*} [AddCommGroup V'] [Module K V']
  [AddCommGroup E'] [Module K E']

/-- Each child stacks its two sets of pulled-back equations. Its inner split is
private, while both children use the same outer split. Taking the range of
the paired outer map preserves this correlation even when a child is singular. -/
theorem two_merge_residual_iff
    (U₀ : V →ₗ[K] E) (U₁ : V' →ₗ[K] E')
    (A₀ : Z →ₗ[K] E) (A₁ : Z →ₗ[K] E')
    (B₀ : W →ₗ[K] E) (B₁ : W →ₗ[K] E') (z : Z) :
    residual ((residual U₀ B₀).prod (residual U₁ B₁))
      ((residual U₀ A₀).prod (residual U₁ A₁)) z = 0 ↔
    ∃ w x₀ x₁, U₀ x₀ = A₀ z - B₀ w ∧ U₁ x₁ = A₁ z - B₁ w := by
  change (Submodule.Quotient.mk _ : _ ⧸ LinearMap.range ((residual U₀ B₀).prod (residual U₁ B₁))) = 0 ↔ _
  rw [Submodule.Quotient.mk_eq_zero]
  constructor
  · rintro ⟨w, hw⟩
    obtain ⟨x₀, h₀⟩ := (residual_eq_iff U₀ A₀ B₀ z w).mp (congrArg Prod.fst hw.symm)
    obtain ⟨x₁, h₁⟩ := (residual_eq_iff U₁ A₁ B₁ z w).mp (congrArg Prod.snd hw.symm)
    exact ⟨w, x₀, x₁, h₀, h₁⟩
  · rintro ⟨w, x₀, x₁, h₀, h₁⟩
    exact ⟨w, Prod.ext ((residual_eq_iff U₀ A₀ B₀ z w).mpr ⟨x₀, h₀⟩).symm
      ((residual_eq_iff U₁ A₁ B₁ z w).mpr ⟨x₁, h₁⟩).symm⟩

/-- Intersect a homogeneous split line with the target chart h = 1.
The equation for the split uses no division. -/
theorem mem_line_slice_iff (d : K) (v w : W) :
    ((1 : K), w) ∈ Submodule.span K {(d, v)} ↔ d ≠ 0 ∧ d • w = v := by
  rw [Submodule.mem_span_singleton]
  constructor
  · rintro ⟨a, ha⟩
    have h : a * d = 1 := congrArg Prod.fst ha
    have hw : a • v = w := congrArg Prod.snd ha
    refine ⟨fun hd => by simp [hd] at h, ?_⟩
    rw [← hw, smul_smul, mul_comm, h, one_smul]
  · rintro ⟨hd, rfl⟩
    exact ⟨d⁻¹, Prod.ext (inv_mul_cancel₀ hd) (by
      change d⁻¹ • d • w = w
      rw [smul_smul, inv_mul_cancel₀ hd, one_smul])⟩

/-- Evaluate the shared-split residual at a target z once both projected child
relations on the affine slice have certified homogeneous generators. -/
theorem two_merge_line_slice_iff
    (U₀ : V →ₗ[K] E) (U₁ : V' →ₗ[K] E')
    (A₀ : Z →ₗ[K] E) (A₁ : Z →ₗ[K] E')
    (B₀ : W →ₗ[K] E) (B₁ : W →ₗ[K] E') (z : Z)
    (d₀ d₁ : K) (v₀ v₁ : W)
    (h₀ : ∀ w, (∃ x, U₀ x = A₀ z - B₀ w) ↔
      ((1 : K), w) ∈ Submodule.span K {(d₀, v₀)})
    (h₁ : ∀ w, (∃ x, U₁ x = A₁ z - B₁ w) ↔
      ((1 : K), w) ∈ Submodule.span K {(d₁, v₁)}) :
    residual ((residual U₀ B₀).prod (residual U₁ B₁))
      ((residual U₀ A₀).prod (residual U₁ A₁)) z = 0 ↔
      d₀ ≠ 0 ∧ d₁ ≠ 0 ∧ d₀ • v₁ = d₁ • v₀ := by
  rw [two_merge_residual_iff]
  constructor
  · rintro ⟨w, x₀, x₁, e₀, e₁⟩
    obtain ⟨hd₀, rfl⟩ := (mem_line_slice_iff ..).mp ((h₀ w).mp ⟨x₀, e₀⟩)
    obtain ⟨hd₁, rfl⟩ := (mem_line_slice_iff ..).mp ((h₁ w).mp ⟨x₁, e₁⟩)
    exact ⟨hd₀, hd₁, smul_comm ..⟩
  · rintro ⟨hd₀, hd₁, he⟩
    let w := d₀⁻¹ • v₀
    have e₀ : d₀ • w = v₀ := by simp [w, smul_smul, hd₀]
    have e₁ : d₁ • w = v₁ := by
      change d₁ • d₀⁻¹ • v₀ = v₁
      rw [smul_comm d₁, ← he, smul_smul, inv_mul_cancel₀ hd₀, one_smul]
    obtain ⟨x₀, f₀⟩ := (h₀ w).mpr ((mem_line_slice_iff ..).mpr ⟨hd₀, e₀⟩)
    obtain ⟨x₁, f₁⟩ := (h₁ w).mpr ((mem_line_slice_iff ..).mpr ⟨hd₁, e₁⟩)
    exact ⟨w, x₀, x₁, f₀, f₁⟩

/-- On the chart h = 1 each child imposes c + A w = 0. Stack rows before
taking the column span so the two children use the same split coefficients.
The digit switch has four split coordinates; neither child needs maximal rank. -/
theorem shared_split_iff_stacked_column_span {I J S : Type*} [Fintype S]
    (A : Matrix I S K) (B : Matrix J S K) (c : I → K) (d : J → K) :
    (∃ w, c + A.mulVec w = 0 ∧ d + B.mulVec w = 0) ↔
      Sum.elim c d ∈ Submodule.span K
        (Set.range (Matrix.col (Sum.elim A B : Matrix (I ⊕ J) S K))) := by
  classical
  rw [← Matrix.range_mulVecLin (Sum.elim A B : Matrix (I ⊕ J) S K)]
  constructor
  · rintro ⟨w, ha, hb⟩
    refine ⟨-w, ?_⟩
    funext i
    cases i with
    | inl i =>
      change A.mulVec (-w) i = c i
      rw [Matrix.mulVec_neg]
      exact congrFun (eq_neg_of_add_eq_zero_left ha).symm i
    | inr j =>
      change B.mulVec (-w) j = d j
      rw [Matrix.mulVec_neg]
      exact congrFun (eq_neg_of_add_eq_zero_left hb).symm j
  · rintro ⟨v, hv⟩
    refine ⟨-v, ?_, ?_⟩
    · rw [Matrix.mulVec_neg]
      have ha : A.mulVec v = c := funext fun i => congrFun hv (Sum.inl i)
      simp [ha]
    · rw [Matrix.mulVec_neg]
      have hb : B.mulVec v = d := funext fun j => congrFun hv (Sum.inr j)
      simp [hb]

/-- In primitive-root coordinates at an even-phase terminal merge, a graph
child maps the opposite primitive split to a prescribed nonprimitive output
and to its own primitive split. If the first child's nonprimitive block is
invertible, eliminate both splits. The second child may be singular. -/
theorem primitive_graph_split_iff
    (C₀ : W ≃ₗ[K] Z) (C₁ : W →ₗ[K] Z) (T₀ T₁ : W →ₗ[K] W) (b₀ b₁ : Z) :
    (∃ x y, C₀ y = b₀ ∧ T₀ y = x ∧ C₁ x = b₁ ∧ T₁ x = y) ↔
      C₁ (T₀ (C₀.symm b₀)) = b₁ ∧ T₁ (T₀ (C₀.symm b₀)) = C₀.symm b₀ := by
  constructor
  · rintro ⟨x, y, h, rfl, hc, ht⟩
    simpa [← h] using And.intro hc ht
  · rintro ⟨hc, ht⟩
    exact ⟨_, _, C₀.apply_symm_apply b₀, rfl, hc, ht⟩

open Matrix BoundaryRelation CorrelatedState
open scoped BigOperators

variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- Full moment response of a square Hankel child on its invertible chart. -/
noncomputable def squareResponse (a : ℕ → K) (z : Ω → K) (s h : ℕ) (u : Ω → K) :
    Ω → K :=
  (evalMatrix z h)ᵀ *ᵥ ((block a s h h)⁻¹ *ᵥ (evalMatrix z h *ᵥ u))

omit [DecidableEq Ω] in
theorem relation_iff_squareResponse (a : ℕ → K) (z : Ω → K) (s h : ℕ)
    (hu : IsUnit (block a s h h).det) (u v : Ω → K) :
    relation a z s h h u v ↔ squareResponse a z s h u = v := by
  constructor
  · rintro ⟨x, hx, hv⟩
    simpa only [squareResponse, ← hx, mulVec_mulVec, nonsing_inv_mul _ hu, one_mulVec] using
      (show (evalMatrix z h)ᵀ *ᵥ x = v from hv)
  · intro hv
    refine ⟨_, ?_, hv⟩
    rw [mulVec_mulVec, mul_nonsing_inv _ hu, one_mulVec]

/-- Eliminate the first child at an actual even-start square. The second
child retains its full relation, including any zero-input moment space. -/
theorem relation_even_target_one_split_iff (a : ℕ → K) (z w : Ω → K) (σ : Ω → Ω)
    (he : ∀ l, a (2 * l) = a l) (ho : ∀ l, a (2 * l + 1) = ∑ q, w q * z q ^ l)
    (hi : Function.Injective z) (hσ : ∀ q, z (σ q) = z q ^ 2)
    (hn : ∀ q, ∃ q', z q' = -z q) (hz : ∀ q, z q ≠ 0) (h2 : (2 : K) ≠ 0)
    (s k : ℕ) (hu : IsUnit (block a s ((k + 1) / 2) ((k + 1) / 2)).det) :
    let force := fun v => -diagonal (fun q => w q * z q ^ s) *ᵥ v
    relation a z (2 * s) k k 0 (target z) ↔ ∃ y, Primitive σ y ∧
      let v := squareResponse a z s ((k + 1) / 2) (force (alpha z + y))
      Primitive σ (v - alpha z) ∧ relation a z (s + 1) (k / 2) (k / 2) (force v) (alpha z + y) := by
  dsimp only
  rw [relation_even a z w σ he ho hσ, mergeEven_target_iff z w σ hi hσ hn hz h2]
  constructor
  · rintro ⟨x, y, hx, hy, h₀, h₁⟩
    have e := (relation_iff_squareResponse a z _ _ hu _ _).mp h₀
    exact ⟨y, hy, by simpa only [e, add_sub_cancel_left] using hx, by simpa only [e] using h₁⟩
  · rintro ⟨y, hy, hv, h₁⟩
    refine ⟨_, y, hv, hy, (relation_iff_squareResponse a z _ _ hu _ _).mpr ?_, ?_⟩
    · rw [add_sub_cancel]
    · simpa only [add_sub_cancel] using h₁

private theorem transport_axis (z : Ω → K) (σ : Ω → Ω) (j : Ω) (c : K) (b : ℕ) : transport z σ b *ᵥ Pi.single j c =
      Pi.single (σ j) (z j ^ b * c) := by
    ext q
    by_cases h : σ j = q
    · subst q
      simp [mulVec, dotProduct_single, transport]
    · simp [mulVec, dotProduct_single, transport, h, Ne.symm h]

/-- Follow a row-parity path with the feedback vector at each split prescribed.
The vector is subtracted after transport, as in the parity merge equations. -/
def forcingPath (z : Ω → K) (σ : Ω → Ω) :
    List (ℕ × (Ω → K)) → (Ω → K) → (Ω → K)
  | [], u => u
  | (b, f) :: tail, u => forcingPath z σ tail (transport z σ b *ᵥ u - f)

/-- A perturbation at root one survives every remaining split with identical
feedback, independently of the parities and the background forcing. -/
theorem forcingPath_one (z : Ω → K) (σ : Ω → Ω) (i : Ω)
    (hz : z i = 1) (hs : σ i = i) (path : List (ℕ × (Ω → K)))
    (u : Ω → K) (c : K) :
    forcingPath z σ path (u + Pi.single i c) =
      forcingPath z σ path u + Pi.single i c := by
  induction path generalizing u with
  | nil => rfl
  | cons step tail ih =>
    rcases step with ⟨b, f⟩
    simp only [forcingPath, mulVec_add, transport_axis, hz, hs, one_pow, one_mul]
    rw [add_sub_right_comm, ih]

/-- An opposite-root perturbation enters the fixed root at the first split.
Its pairing at any descendant depends only on the row's root-one coordinate. -/
theorem forcingPath_neg_pairing (z : Ω → K) (σ : Ω → Ω) (i j : Ω)
    (hi : z i = 1) (hj : z j = -1) (hs : σ i = i) (ht : σ j = i)
    (b : ℕ) (f u row : Ω → K) (tail : List (ℕ × (Ω → K))) (c : K) :
    row ⬝ᵥ (forcingPath z σ ((b, f) :: tail) (u + Pi.single j c) -
      forcingPath z σ ((b, f) :: tail) u) = row i * ((-1 : K) ^ b * c) := by
  simp only [forcingPath, mulVec_add, transport_axis, ht, hj]
  rw [add_sub_right_comm, forcingPath_one z σ i hi hs, add_sub_cancel_left,
    dotProduct_single]

/-- Pull a single-root query through an odd shift. Opposite output coordinates
fix the sum and difference on every square fibre. The two rectangular child
relations retain all remaining coordinates and share the same half moments. -/
theorem relation_odd_axis_iff (a : ℕ → K) (z w : Ω → K) (σ neg : Ω → Ω)
    (he : ∀ l, a (2 * l) = a l) (ho : ∀ l, a (2 * l + 1) = ∑ q, w q * z q ^ l)
    (hi : Function.Injective z) (hσ : ∀ q, z (σ q) = z q ^ 2)
    (hn : ∀ q, z (neg q) = -z q) (h2 : (2 : K) ≠ 0)
    (s m n : ℕ) (j : Ω) (c : K) (v : Ω → K) :
    relation a z (2 * s + 1) m n (Pi.single j c) v ↔ ∃ odd even,
      relation a z (s + 1) ((m + 1) / 2) (n / 2)
        (Pi.single (σ j) c - diagonal (fun q => w q * z q ^ s) *ᵥ even) odd ∧
      relation a z (s + 1) (m / 2) ((n + 1) / 2)
        (Pi.single (σ j) (z j * c) - diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ odd) even ∧
      ∀ q, 2 * even (σ q) = v q + v (neg q) ∧
        2 * (z q * odd (σ q)) = v q - v (neg q) := by
  rw [relation_odd a z w σ he ho hσ]
  simp only [mergeOdd, transport_axis, pow_zero, one_mul, pow_one]
  apply exists_congr
  intro odd
  apply exists_congr
  intro even
  apply and_congr_right
  intro _
  apply and_congr_right
  intro _
  simp only [funext_iff, Pi.add_apply, transport_transpose_apply, pow_one, pow_zero, one_mul]
  constructor
  · intro h q
    have hs : σ (neg q) = σ q := hi (by rw [hσ, hσ, hn, neg_sq])
    have hp := h (neg q)
    rw [hs, hn] at hp
    constructor
    · linear_combination h q + hp
    · linear_combination h q - hp
  · intro h q
    apply mul_left_cancel₀ h2
    linear_combination (h q).1 + (h q).2

/-- A repeat sends the tall rectangle to an odd-start rectangle. Its three
input modes are an axis and an opposite pair. On the common square fibre the
tall child sees their sum and the square child sees their weighted difference.
The same inner moments must realize both equations. -/
theorem repeat_tall_three_mode_iff (a : ℕ → K) (z w : Ω → K) (σ : Ω → Ω)
    (he : ∀ l, a (2 * l) = a l) (ho : ∀ l, a (2 * l + 1) = ∑ q, w q * z q ^ l)
    (hi : Function.Injective z) (hσ : ∀ q, z (σ q) = z q ^ 2)
    (j h l : Ω) (hop : z l = -z h) (s k : ℕ) (c x y : K) (v : Ω → K) :
    relation a z (2 * s + 1) (2 * k + 2) (2 * k + 1)
      (Pi.single j c + (Pi.single h x + Pi.single l y)) v ↔ ∃ odd even,
      relation a z (s + 1) (k + 1) k
        (Pi.single (σ j) c + Pi.single (σ h) (x + y) -
          diagonal (fun q => w q * z q ^ s) *ᵥ even) odd ∧
      relation a z (s + 1) (k + 1) (k + 1)
        (Pi.single (σ j) (z j * c) + Pi.single (σ h) (z h * (x - y)) -
          diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ odd) even ∧
      (transport z σ 1)ᵀ *ᵥ odd + (transport z σ 0)ᵀ *ᵥ even = v := by
  have hs : σ l = σ h := hi (by rw [hσ, hσ, hop, neg_sq])
  rw [relation_odd a z w σ he ho hσ]
  simp only [mergeOdd, mulVec_add, transport_axis, pow_zero, pow_one, one_mul,
    hs, hop, ← Pi.single_add, mul_sub, neg_mul, ← sub_eq_add_neg,
    show (2 * k + 2 + 1) / 2 = k + 1 by omega,
    show (2 * k + 1) / 2 = k by omega,
    show (2 * k + 2) / 2 = k + 1 by omega]

/-- Pull opposite-root forcing through an odd-start wide window. The square and
wide grandchildren see the sum and weighted difference on one square fibre.
The output fixes the even moment and the root-weighted odd moment on each fibre. -/
theorem odd_wide_opposite_forcing_iff (a : ℕ → K) (z w : Ω → K) (σ neg : Ω → Ω)
    (he : ∀ j, a (2 * j) = a j) (ho : ∀ j, a (2 * j + 1) = ∑ q, w q * z q ^ j)
    (hi : Function.Injective z) (hσ : ∀ q, z (σ q) = z q ^ 2)
    (hn : ∀ q, z (neg q) = -z q) (h2 : (2 : K) ≠ 0)
    (s k : ℕ) (h : Ω) (x y : K) (v : Ω → K) :
    relation a z (2 * s + 1) (2 * k) (2 * k + 1)
      (Pi.single h x + Pi.single (neg h) y) v ↔ ∃ odd even,
      relation a z (s + 1) k k
        (Pi.single (σ h) (x + y) - diagonal (fun q => w q * z q ^ s) *ᵥ even) odd ∧
      relation a z (s + 1) k (k + 1)
        (Pi.single (σ h) (z h * (x - y)) -
          diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ odd) even ∧
      ∀ q, 2 * even (σ q) = v q + v (neg q) ∧
        2 * (z q * odd (σ q)) = v q - v (neg q) := by
  have hs (q : Ω) : σ (neg q) = σ q := hi (by rw [hσ, hσ, hn, neg_sq])
  rw [relation_odd a z w σ he ho hσ]
  simp only [mergeOdd, mulVec_add, transport_axis, hs, hn, pow_zero, pow_one, one_mul,
    ← Pi.single_add, mul_sub, neg_mul, ← sub_eq_add_neg,
    show (2 * k + 1) / 2 = k by omega, show (2 * k) / 2 = k by omega,
    show (2 * k + 1 + 1) / 2 = k + 1 by omega]
  apply exists_congr
  intro odd
  apply exists_congr
  intro even
  apply and_congr_right
  intro _
  apply and_congr_right
  intro _
  simp only [funext_iff, Pi.add_apply, transport_transpose_apply, pow_zero, pow_one, one_mul]
  constructor
  · intro hv q
    have hp := hv (neg q)
    rw [hs, hn] at hp
    exact ⟨by linear_combination hv q + hp, by linear_combination hv q - hp⟩
  · intro hv q
    apply mul_left_cancel₀ h2
    linear_combination (hv q).1 + (hv q).2

/-- Transport a pair of annihilating child rows. The two matching identities
are linear equalities on the inner even and odd moments, respectively. -/
theorem mergeOdd_child_covectors (z w : Ω → K) (σ : Ω → Ω) (s : ℕ)
    (R₀ R₁ : Relation K Ω) (A B C D L : (Ω → K) →ₗ[K] K)
    (h₀ : ∀ u v, R₀ u v → A u + B v = 0)
    (h₁ : ∀ u v, R₁ u v → C u + D v = 0)
    (even_match : ∀ e, D e - A (diagonal (fun q => w q * z q ^ s) *ᵥ e) =
      L ((transport z σ 0)ᵀ *ᵥ e))
    (odd_match : ∀ o, B o - C (diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ o) =
      L ((transport z σ 1)ᵀ *ᵥ o))
    {u v} (h : mergeOdd z w σ s R₀ R₁ u v) :
    A (transport z σ 0 *ᵥ u) + C (transport z σ 1 *ᵥ u) + L v = 0 := by
  obtain ⟨o, e, h₀', h₁', rfl⟩ := h
  have p := h₀ _ _ h₀'
  have q := h₁ _ _ h₁'
  rw [map_sub] at p q
  rw [map_add, ← even_match, ← odd_match]
  linear_combination p + q

/-- The split-dependent part of a pair of child covectors pulled back to the
opposite inputs. Coefficients are read on their common square fibre. -/
theorem repeat_pair_covector (z A B x y : K) :
    A * (x + y) + B * (z * (x - y)) =
      (A + z * B) * x + (A - z * B) * y := by ring

/-- In the reduced split equations for the probe line, the common even
child fixes all four coordinates. The switch odd fibre is a line with
parameter t; the repeat odd fibre fixes the fourth coordinate to -h.
This eliminates the reduced equations, independently of their extraction. -/
theorem probe_split_transport (h : K) (h2 : (2 : K) ≠ 0) :
    (∀ t : K, ((-h, (0 : K), h, h) = (t - 2*h, t - h, t, t) ↔ t = h)) ∧
    (((-h, (0 : K), h, h) = (-3*h, -2*h, -h, -h)) ↔ h = 0) := by
  constructor
  · intro t
    constructor
    · intro he
      exact (congrArg (fun w : K × K × K × K => w.2.2.2) he).symm
    · rintro rfl
      simp only [Prod.mk.injEq, sub_self, and_true]
      ring
  · constructor
    · intro he
      have hh : h = -h := (Prod.mk.inj (Prod.mk.inj (Prod.mk.inj he).2).2).2
      exact (mul_eq_zero.mp (show (2 : K) * h = 0 by linear_combination hh)).resolve_left h2
    · rintro rfl
      simp

#print axioms probe_split_transport

/-- On the reduced F₅ switch fibres after 50 repeats, adding s times
the root-one forcing to h times the normalized probe is invisible to
moments one and three. Full compatibility cuts out exactly s = 0. -/
theorem switch_probe_plane (h s : ZMod 5) :
    (∃ t : ZMod 5, -h + 2*s = -2*h + t ∧ h + 4*s = 2*s + t) ∧
    ((∃ t : ZMod 5, (-h + 2*s, 4*s, h + 4*s, h + 2*s) =
      (-2*h + t, -h + 3*s + t, 2*s + t, 4*s + t)) ↔ s = 0) := by
  constructor
  · exact ⟨h + 2*s, by ring, by ring⟩
  · constructor
    · rintro ⟨t, ht⟩
      have h₁ := (Prod.mk.inj ht).1
      have h₄ := congrArg (fun w : ZMod 5 × ZMod 5 × ZMod 5 × ZMod 5 => w.2.2.2) ht
      have hc : (4 : ZMod 5) * s = 0 := by linear_combination h₁ - h₄
      exact (show ∀ a : ZMod 5, 4 * a = 0 → a = 0 by decide) s hc
    · rintro rfl
      refine ⟨h, ?_⟩
      simp <;> ring

#print axioms switch_probe_plane

/-- On the computed reachable ray at the 50-repeat exit, the even point has
first minus third moment equal to x, while the odd line has value -x.
Either coordinate separately can be matched at every scale. -/
theorem reachable_switch_pair (x : ZMod 5) :
    (∃ t : ZMod 5, 2*x = t) ∧ (∃ t : ZMod 5, x = x+t) ∧
    ((∃ t : ZMod 5, 2*x = t ∧ x = x+t) ↔ x = 0) := by
  refine ⟨⟨2*x, rfl⟩, ⟨0, by simp⟩, ?_⟩
  constructor
  · rintro ⟨t, rfl, h⟩
    have hz : 2*x = 0 := by linear_combination -h
    exact (show ∀ a : ZMod 5, 2*a = 0 → a = 0 by decide) x hz
  · rintro rfl
    exact ⟨0, by simp⟩

#print axioms reachable_switch_pair

end FunctionFieldLittlewood.TargetPreimage
