module

public import Mathlib.LinearAlgebra.Basis.VectorSpace
public import Mathlib.Algebra.Module.Projective

@[expose] public section

namespace FunctionFieldLittlewood.TargetPreimage

variable {K Z W : Type*} [Field K] [AddCommGroup Z] [Module K Z]
  [AddCommGroup W] [Module K W]

/-- Row membership without choosing independent equations. -/
theorem sibling_row_iff (C : Z →ₗ[K] W) (f : Z →ₗ[K] K) :
    (∃ l : W →ₗ[K] K, l.comp C = f) ↔ ∀ d, C d = 0 → f d = 0 := by
  constructor
  · rintro ⟨l, rfl⟩ d hd
    simp [hd]
  · intro h
    obtain ⟨g, hg⟩ := C.rangeRestrict.exists_rightInverse_of_surjective C.range_rangeRestrict
    obtain ⟨l, hl⟩ := (f.comp g).exists_extend
    refine ⟨l, ?_⟩
    ext x
    have he : C (g (C.rangeRestrict x)) = C x :=
      congrArg Subtype.val (LinearMap.congr_fun hg (C.rangeRestrict x))
    have hf := h (g (C.rangeRestrict x) - x) (by rw [map_sub, he, sub_self])
    rw [map_sub, sub_eq_zero] at hf
    exact (LinearMap.congr_fun hl (C.rangeRestrict x)).trans hf

/-- C stacks the first two siblings, including their private variables.
On primitive forcing variations the third row R sees only a times the
opposite-root difference D. The two causes of constancy can overlap. -/
theorem repeat_constant_iff (C : Z →ₗ[K] W) (R D : Z →ₗ[K] K) (a : K)
    (h : ∀ d, C d = 0 → R d = a * D d) :
    (∃ l : W →ₗ[K] K, l.comp C = R) ↔
      a = 0 ∨ ∃ l : W →ₗ[K] K, l.comp C = D := by
  rw [sibling_row_iff, sibling_row_iff C D]
  constructor
  · intro hr
    by_cases ha : a = 0
    · exact Or.inl ha
    exact Or.inr fun d hd => (mul_eq_zero.mp ((h d hd).symm.trans (hr d hd))).resolve_left ha
  · intro hc d hd
    rw [h d hd]
    exact mul_eq_zero.mpr (hc.imp_right fun hD => hD d hd)

/-- A rejection certificate uses only the stacked equations
and their right hand side. No selected origin occurs in the certificate. -/
theorem repeat_reject_iff (C : Z →ₗ[K] W) (R : Z →ₗ[K] K) (b : W)
    (hb : ∃ z, C z = b) :
    (¬ ∃ x, C x = b ∧ R x = 0) ↔
      ∃ l : W →ₗ[K] K, l.comp C = R ∧ l b ≠ 0 := by
  obtain ⟨z, rfl⟩ := hb
  constructor
  · intro hn
    have hc : ∀ d, C d = 0 → R d = 0 := by
      intro d hd
      by_contra hne
      apply hn
      refine ⟨z - (R z / R d) • d, ?_, ?_⟩
      · simp [hd]
      · rw [map_sub, map_smul, smul_eq_mul, div_mul_cancel₀ _ hne, sub_self]
    obtain ⟨l, hl⟩ := (sibling_row_iff C R).mpr hc
    exact ⟨l, hl, fun he => hn ⟨z, rfl, (LinearMap.congr_fun hl z).symm.trans he⟩⟩
  · rintro ⟨l, hl, hn⟩ ⟨x, hx, hr⟩
    apply hn
    rw [← hx]
    exact (LinearMap.congr_fun hl x).trans hr

/-- Separate the background value m b from the difference contribution.
The decomposition R = m C + a D is available by sibling_row_iff applied
to R - a • D under the direction hypothesis of repeat_constant_iff. -/
theorem repeat_reject_split (C : Z →ₗ[K] W) (R D : Z →ₗ[K] K) (a : K)
    (m : W →ₗ[K] K) (h : ∀ x, R x = m (C x) + a * D x)
    (b : W) (hb : ∃ z, C z = b) :
    (¬ ∃ x, C x = b ∧ R x = 0) ↔
      (a = 0 ∧ m b ≠ 0) ∨
      (a ≠ 0 ∧ ∃ l : W →ₗ[K] K, l.comp C = D ∧ m b + a * l b ≠ 0) := by
  constructor
  · intro hn
    obtain ⟨r, hr, _⟩ := (repeat_reject_iff C R b hb).mp hn
    obtain ⟨z, hz⟩ := hb
    have hv : m b + a * D z ≠ 0 := by
      rw [← hz, ← h]
      exact fun he => hn ⟨z, hz, he⟩
    by_cases ha : a = 0
    · exact Or.inl ⟨ha, by simpa [ha] using hv⟩
    have hd : ∀ d, C d = 0 → R d = a * D d := by
      intro d he
      simp [h, he]
    obtain ⟨l, hl⟩ := ((repeat_constant_iff C R D a hd).mp ⟨r, hr⟩).resolve_left ha
    have he : l b = D z := by rw [← hz]; exact LinearMap.congr_fun hl z
    exact Or.inr ⟨ha, l, hl, by rwa [he]⟩
  · rintro cases ⟨x, hx, hr⟩
    rw [h, hx] at hr
    rcases cases with ⟨ha, hn⟩ | ⟨_, l, hl, hn⟩
    · exact hn (by simpa [ha] using hr)
    · have he : l b = D x := by rw [← hx]; exact LinearMap.congr_fun hl x
      exact hn (by rwa [he])

#print axioms repeat_reject_split
#print axioms repeat_constant_iff
#print axioms repeat_reject_iff

end FunctionFieldLittlewood.TargetPreimage
