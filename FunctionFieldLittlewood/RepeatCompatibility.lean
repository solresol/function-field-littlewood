module

public import FunctionFieldLittlewood.TargetPreimage
public import FunctionFieldLittlewood.ParityDescent

@[expose] public section

/-! The (1,1) exit of the (126,8) repeat over F₅. The boundary charts and
square child row spaces at lengths 50 and 51 are computed externally.
A shared square relation also gives a weighted swap of the two direction
spaces at any odd start. Primitive nonsquareness makes line fibres transverse. -/

namespace FunctionFieldLittlewood.RepeatCompatibility

open Matrix CorrelatedState TargetPreimage

section Directions

variable {K Ω : Type*} [Field K]
abbrev Split (K Ω : Type*) := (Ω → K) × (Ω → K)

/-- Coordinates are (even half, odd half). Multiplying the odd half by its
root accounts for the one-step change of exponent in the odd-row feedback. -/
def weightedSwap (z : Ω → K) (d : Split K Ω) : Split K Ω := (z * d.2, d.1)

variable [Fintype Ω] [DecidableEq Ω]

/-- Direction tests for the two rows of an odd-start merge at fixed forcing
and output. The two halves vanish on the square-root image. -/
def evenDirection (z w : Ω → K) (σ : Ω → Ω) (s : ℕ) (R : Relation K Ω)
    (d : Split K Ω) : Prop :=
  Primitive σ d.1 ∧ Primitive σ d.2 ∧
    R (-(diagonal (fun q => w q * z q ^ s) *ᵥ d.1)) d.2

def oddDirection (z w : Ω → K) (σ : Ω → Ω) (s : ℕ) (R : Relation K Ω)
    (d : Split K Ω) : Prop :=
  Primitive σ d.1 ∧ Primitive σ d.2 ∧
    R (-(diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ d.2)) d.1

/-- When the child relation is the same, each odd direction is the inverse
image of an even direction under the weighted swap, for arbitrary phase s. -/
theorem oddDirection_iff_swap (z w : Ω → K) (σ : Ω → Ω) (s : ℕ) (R : Relation K Ω)
    (hz : ∀ i, z i ≠ 0) (d : Split K Ω) :
    oddDirection z w σ s R d ↔ evenDirection z w σ s R (weightedSwap z d) := by
  have feedback : diagonal (fun q => w q * z q ^ (s + 1)) *ᵥ d.2 =
      diagonal (fun q => w q * z q ^ s) *ᵥ (z * d.2) := by
    ext i
    simp [mulVec_diagonal, pow_succ, mul_assoc]
  have prim : Primitive σ (z * d.2) ↔ Primitive σ d.2 := by
    simp [Primitive, hz]
  simp only [oddDirection, evenDirection, weightedSwap, feedback, prim, and_left_comm]

/-- If the even directions lie on one line, the common direction is zero.
This applies over the prime field when its primitive roots are nonsquares.
The assertion concerns uniqueness of a compatible split when one exists. -/
theorem common_direction_zero_of_line (z w : Ω → K) (σ : Ω → Ω) (s : ℕ) (R : Relation K Ω)
    (hz : ∀ i, z i ≠ 0) (hns : ∀ i ∉ Set.range σ, ¬ IsSquare (z i))
    (g : Split K Ω) (hline : ∀ d, evenDirection z w σ s R d → d ∈ Submodule.span K {g})
    (d : Split K Ω) (he : evenDirection z w σ s R d) (ho : oddDirection z w σ s R d) :
    d = 0 := by
  obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp (hline d he)
  obtain ⟨b, hb⟩ := Submodule.mem_span_singleton.mp
    (hline _ ((oddDirection_iff_swap z w σ s R hz d).mp ho))
  by_cases ha₀ : a = 0
  · simpa [ha₀] using ha.symm
  have eigen : weightedSwap z d = (b / a) • d := by
    calc
      weightedSwap z d = b • g := hb.symm
      _ = (b / a) • (a • g) := by rw [smul_smul, div_mul_cancel₀ b ha₀]
      _ = (b / a) • d := by rw [ha]
  have vanish (i : Ω) : d.1 i = 0 ∧ d.2 i = 0 := by
    by_cases hi : i ∈ Set.range σ
    · obtain ⟨j, rfl⟩ := hi
      exact ⟨he.1 j, he.2.1 j⟩
    have h₁ : z i * d.2 i = (b / a) * d.1 i := congrArg (fun v => v.1 i) eigen
    have h₂ : d.1 i = (b / a) * d.2 i := congrArg (fun v => v.2 i) eigen
    apply ParityDescent.nonsquare_pair_zero _ _ _ (hns i hi)
    linear_combination (d.1 i)*h₂ - (d.2 i)*h₁
  exact Prod.ext (funext fun i => (vanish i).1) (funext fun i => (vanish i).2)

omit [Fintype Ω] [DecidableEq Ω] in
/-- Decide whether an offset between two nonempty line fibres lies in the
sum of their directions. The odd generator g and its even weighted swap
give a nonsingular 2-by-2 system at any active nonsquare root j.
Its two minors determine the coefficients and only the other roots need
to be checked. No division by an individual moment coordinate is needed. -/
theorem offset_in_swap_span_iff (z : Ω → K) (g offset : Split K Ω) (j : Ω)
    (hns : ¬ IsSquare (z j)) (active : g.1 j ≠ 0 ∨ g.2 j ≠ 0) :
    let D := (g.1 j)^2 - z j * (g.2 j)^2
    let A := g.1 j * offset.1 j - z j * g.2 j * offset.2 j
    let B := g.1 j * offset.2 j - g.2 j * offset.1 j
    (∃ a b : K, offset = a • g + b • weightedSwap z g) ↔
      ∀ i ≠ j, D * offset.1 i = A * g.1 i + B * (z i * g.2 i) ∧
               D * offset.2 i = A * g.2 i + B * g.1 i := by
  dsimp only
  let D := (g.1 j)^2 - z j * (g.2 j)^2
  let A := g.1 j * offset.1 j - z j * g.2 j * offset.2 j
  let B := g.1 j * offset.2 j - g.2 j * offset.1 j
  have hD : D ≠ 0 := by
    intro h
    obtain ⟨he, ho⟩ := ParityDescent.nonsquare_pair_zero _ _ _ hns (sub_eq_zero.mp h)
    exact active.elim (· he) (· ho)
  constructor
  · rintro ⟨a, b, rfl⟩ i _
    dsimp [weightedSwap]
    constructor <;> ring
  · intro rows
    refine ⟨A / D, B / D, ?_⟩
    have allRows (i : Ω) : D * offset.1 i = A * g.1 i + B * (z i * g.2 i) ∧
        D * offset.2 i = A * g.2 i + B * g.1 i := by
      by_cases h : i = j
      · subst i
        dsimp [A, B, D]
        constructor <;> ring
      · exact rows i h
    apply Prod.ext <;> funext i
    · change offset.1 i = A / D * g.1 i + B / D * (z i * g.2 i)
      field_simp [hD]
      linear_combination (allRows i).1
    · change offset.2 i = A / D * g.2 i + B / D * g.1 i
      field_simp [hD]
      linear_combination (allRows i).2

end Directions

abbrev F := ZMod 5

/-- In a forcing or output vector the entries are in root order 1,2,3,4.
In a shared split they are the primitive even pair followed by the odd pair. -/
structure Four where
  a : F
  b : F
  c : F
  d : F

abbrev Boundary := Four × Four

/-- Both local starts are 1 mod 8. The even-row child takes the odd half
as output and receives feedback from the even primitive pair. -/
def evenQuery (p : Boundary) (w : Four) : Boundary :=
  let (u, v) := p
  (⟨u.a + u.d, -3*w.a, -3*w.b, u.b + u.c⟩,
   ⟨3*(v.a-v.d), w.c, w.d, 4*(v.b-v.c)⟩)

/-- The odd-row child takes the even half as output. -/
def oddQuery (p : Boundary) (w : Four) : Boundary :=
  let (u, v) := p
  (⟨u.a - u.d, -6*w.c, -9*w.d, 2*u.b + 3*u.c⟩,
   ⟨3*(v.a+v.d), w.a, w.b, 3*(v.b+v.c)⟩)

/-- The two sibling shapes coincide at each length. This square is a
graph over all four forcing coordinates. -/
def square50 (p : Boundary) : Prop :=
  let (u, v) := p
  v.a = 4*u.a + 2*u.b + u.c ∧
  v.b = 2*u.a + 2*u.b + 3*u.c + 3*u.d ∧
  v.c = u.a + 3*u.b + 3*u.c + u.d ∧
  v.d = 3*u.b + u.c

/-- In the next square, forcing has one relation and output coordinate
one is free. The last three equations use that free coordinate. -/
def square51 (p : Boundary) : Prop :=
  let (u, v) := p
  u.d = 2*u.a + 2*u.b + 4*u.c ∧
  v.b = u.a + u.b + v.a ∧
  v.c = 2*u.a + 3*u.c + 2*v.a ∧
  v.d = 2*u.a + 2*v.a

/-- Homogenized planes reached after the off-path sibling constraints.
The scale h = 1 gives the normalized query and x,y are its first two
forcing coordinates. -/
def plane50 (h x y : F) : Boundary :=
  (⟨x, y, h+x+4*y, 3*x⟩, ⟨h+x, h+x+2*y, 4*y, h⟩)

def plane51 (h x y : F) : Boundary :=
  (⟨x, y, 3*y, 4*h+3*x+4*y⟩, ⟨2*h+3*x, 2*h+4*y, 2*h+2*x, 2*h+4*x+y⟩)

/-- Reduced sibling responses, with both moments still expressed on the
same boundary. -/
theorem responses50 (h x y : F) (w : Four) :
    (square50 (evenQuery (plane50 h x y) w) ↔
      w.a = x+y+2*h ∧ w.b = -x+3*y+h ∧ w.c = -x+2*y+2*h ∧ w.d = -y-h) ∧
    (square50 (oddQuery (plane50 h x y) w) ↔
      w.a = -h ∧ w.b = -2*x ∧ w.c = -2*x+2*y-2*h ∧ w.d = 2*x-y+2*h) := by
  cases w
  dsimp [square50, evenQuery, oddQuery, plane50]
  constructor <;> constructor <;> rintro ⟨_, _, _, _⟩ <;> refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

/-- The last moment is a free parameter on each nonempty line. Each child
also imposes its own condition on x,y before the lines can be compared. -/
theorem responses51 (h x y : F) (w : Four) :
    (square51 (evenQuery (plane51 h x y) w) ↔
      y = 2*h ∧ w.a + 2*w.d = 2*x ∧ w.b = w.d - 2*x - 2*h ∧ w.c = w.d + h) ∧
    (square51 (oddQuery (plane51 h x y) w) ↔
      y = 3*x+h ∧ w.a + 2*w.d = -2*y ∧ w.b = -2*w.d-y ∧ w.c = 2*w.d-y) := by
  cases w
  dsimp [square51, evenQuery, oddQuery, plane51]
  constructor <;> constructor <;> rintro ⟨_, _, _, _⟩ <;> refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

/-- At length 50 the two independent compatibility conditions are y=h
(first minus third discrepancy) and x=h (third discrepancy). -/
theorem common_split50 (h x y : F) :
    (∃ w, square50 (evenQuery (plane50 h x y) w) ∧ square50 (oddQuery (plane50 h x y) w)) ↔
      x = h ∧ y = h := by
  constructor
  · rintro ⟨w, he, ho⟩
    obtain ⟨_, _, _, _⟩ := (responses50 h x y w).1.mp he
    obtain ⟨_, _, _, _⟩ := (responses50 h x y w).2.mp ho
    constructor <;> grind
  · rintro ⟨hx, hy⟩
    subst x
    subst y
    let w : Four := ⟨4*h, 3*h, 3*h, 3*h⟩
    exact ⟨w, (responses50 _ _ _ w).1.mpr (by dsimp [w]; grind),
      (responses50 _ _ _ w).2.mpr (by dsimp [w]; grind)⟩

/-- At length 51 the domain equations force x=y=2h. The two fibres there
require the same quantity w.a + 2*w.d to equal 4h and h. Thus the joint
kernel in homogenized boundary coordinates is zero. -/
theorem common_split51 (h x y : F) :
    (∃ w, square51 (evenQuery (plane51 h x y) w) ∧ square51 (oddQuery (plane51 h x y) w)) ↔
      h = 0 ∧ x = 0 ∧ y = 0 := by
  constructor
  · rintro ⟨w, he, ho⟩
    obtain ⟨_, _, _, _⟩ := (responses51 h x y w).1.mp he
    obtain ⟨_, _, _, _⟩ := (responses51 h x y w).2.mp ho
    grind
  · rintro ⟨rfl, rfl, rfl⟩
    exact ⟨⟨0, 0, 0, 0⟩, by simp [square51, evenQuery, oddQuery, plane51]⟩

#print axioms oddDirection_iff_swap
#print axioms common_direction_zero_of_line
#print axioms offset_in_swap_span_iff
#print axioms responses50
#print axioms responses51
#print axioms common_split50
#print axioms common_split51

end FunctionFieldLittlewood.RepeatCompatibility
