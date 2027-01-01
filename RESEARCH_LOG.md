# Research log

## Saturday 2 January 2027 (Sydney)

Can the first two siblings certify each cause of a constant third
residual, including its value, without propagating a chosen lift?
[RepeatObstruction](FunctionFieldLittlewood/RepeatObstruction.lean)
gives an exact scalar criterion over a field. Stack normalization and
the first two sibling equations as C x = b, assumed consistent. Include
private splits in x, as in search/common_exit_rectangle.py reached.
Pull back the third row R and primitive forcing difference D = u₂ − u₃
along the same path. For pure primitive forcing variations the odd
split gives R d = a D d on ker C (a = E₂ in yesterday's coordinates).
This last identification is input to the Lean argument.

By sibling_row_iff, R − a D = m C for some row m, even for redundant C.
repeat_constant_iff says R is constant exactly if a = 0 or D = l C.
repeat_reject_split proves rejection for a = 0 exactly when m b ≠ 0.
For a ≠ 0 it requires D = l C and m b + a l b ≠ 0. Otherwise some
lift passes. These evaluations are independent of row representatives
since b is in the image. Neither mechanism forces acceptance abstractly:
take C(x,y)=x, b=1, D=x, and vary m freely. The open issue is how
the actual repeat constrains m.

Replay of yesterday's exact F₅ inputs and endpoints (no randomness):
at 14, D(d)=3, a=0 and m b=3. At 32, D(d)=0 and D(z)=2,
so a=2 gives m b=1 and the two nonzero terms 1+4 cancel.
Python 3.12.14, python3 -m search.repeat_rank_separator (2.30 s),
then subtract a D(z) from Ez. Guarded Lean 4.35.0 lake build
FunctionFieldLittlewood.RepeatObstruction (8.42 s), unchanged pins.
All three printed theorem dependencies use only propext, Classical.choice
and Quot.sound. Finite replay and path identification remain outside Lean.

Mathematical progress on conditional auxiliary transport only. No
uniform Δ bound, change to r=1, or characteristic-two result. Latest
in-tree weekly review found was 12 December, consulted 2 January.
[Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1)
concerns odd-characteristic failure as recorded there. No new literature
or priority claim.

## Friday 1 January 2027 (Sydney)

Can the two border rank gains and the rank of the residual on reachable
directions decide third-sibling compatibility? No, even on the same
repeat exit with full primitive square rank.

Over F₅ start at (q,k)=(126,8), append L copies of (1,1) then
(1,1),(0,1),(1,1),(1,1) by doubling and adding, t=q+1. Follow row
parities (1,0,0) from the square with zero forcing and root-one moment
one, all others zero. Write (a,h+1,h) for the third off-path shape.
At shift a use S, W₋, W₊ of 30 December with square size h.
For each shape use 12 parameters (parent forcing, moments, private
split). C stacks the two child annihilators composed with their split
maps. P selects parent forcing and moments at roots 2,3. Then ker C
projects to the relation by definition of the parity merge. At L=14
and 32 the pairs (rank C, rank [C;P]) are respectively (8,12),
(7,11),(7,11) in S,W₋,W₊ order for both lengths. Hence there is no
shared equation and W₊ supplies one equation E.

After two siblings the exact line is z + F₅ d in forcing then moment
order (roots 1,2,3,4). Digits below are individual field elements.

| L | E | z | d | Ed | Ez |
|---|---|---|---|---|---|
|14|10043232|00344330|01300000|0|3|
|32|12341324|00304204|01100000|0|0|

Thus the third sibling admits none versus all five. The mechanisms
differ. On a pure primitive forcing direction the odd row split sends
those two entries to a multiple of their difference at root 4, since
2 = −3. Thus Ed factors as E₂(d₂−d₃) with one-based forcing indices.
At 14 the coefficient vanishes, at 32 the difference vanishes. This
refutes the rank summary, leaving open a rule using the actual maps.
Passing this sibling does not imply passing the remaining square.

Deterministic exploration L=0..59 both exits, then 0..500 repeat only
looking for a stronger collision (no opposite constant outcomes found
with identical normalized row or identical direction among five-point
lines with full primitive square rank). Reproduce the separating pair
with python3 -m search.repeat_rank_separator from the project root
(Python 3.12.14 standard library, 0.65 s). All 625 private choices per
reachable point replayed at each split. Exterior recursion cross-checks
S, W₊ and its transpose at the final sibling, not the entire path.

Auxiliary computational progress toward Δₚ=2N only. No uniform bound,
Lean claim or change to r=1 or characteristic two. Latest available
[review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
was 12 December. [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)
abstract checked 1 January Sydney covers every irreducible P in odd
characteristic, a different assertion from sharpness for this stream.

## Thursday 31 December 2026 (Sydney)

Can one digit update both projected border rank and the reachable
residual without choosing an inverse? In MergeResidual.lean,
digit_projection_rank gives rank(P on ker C) = rank(C,P) − rank C
for a finite-dimensional parameter space. For Wednesday's test take
parameters for each of S, W₋ and W₊ separately, impose the digit's
matching equations C and read the primitive output P. The change from
square to border is the gain in stacked rank minus the gain in matching
rank. Redundant parameters are harmless.

For a compatible lift z and incoming directions D, digit_affine_image
gives the exact output Pz + P(D ∩ ker C). With the first split still
among the parameters, digit_next_sibling_iff tests absorption by the
next private split U using P = A modulo range U. Thus even when the
direction image vanishes, feasibility requires Pz = 0. This explains
why the rank calculation alone does not evaluate a constant. Whether
actual repeat digits constrain that constant remains unresolved.

Verification progress toward Δₚ = 2N. These are general Lean lemmas.
No identification with the concrete repeat maps yet, no new search,
no change to r=1 or characteristic two. From dcb7f84, shared check.py
passed, guarded lake build FunctionFieldLittlewood.MergeResidual took
7.2 s with Lean 4.35.0 and locked mathlib 56a00585. Axiom reports use
only propext, Classical.choice and Quot.sound or subsets.
Latest available [weekly review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
was 12 December. [Lai–Sprang v1](https://arxiv.org/abs/2606.00633)
abstract checked 31 December Sydney covers every irreducible P over
odd-characteristic fields. The prescribed stream's sharp constant is
a separate question.

## Wednesday 30 December 2026 (Sydney)

Can the third sibling domains nest for structural reasons? Yes. For the
F₅ split at a common shift, the following test needs only the square
and the primitive projections of its two distinct one-dimensional
extensions. It does not assume square invertibility.

Write R(m,n) for the relation (u,v) with Hx=U_m u and v=U_nᵀx at fixed
shift, as in search/terminal_boundary_relation.py. Its orthogonal under
the pairing a·v − b·u is R(n,m). Indeed annihilation says the row
(−bᵀ,aᵀU_nᵀ) kills the kernel of [−U_m,H], hence is a row combination
with multiplier y, giving b=U_mᵀy and Hᵀy=U_n a. The converse follows
by substitution. The free split parameters independently fill all four
primitive forcing and moment coordinates (roots 2,3), by nonzero
scaling and permutation. Thus the incoming equations are exactly the
transpose relation intersected with K, the kernel of primitive projection
π, pulled back by the pairing. This pullback is injective on K since
the four remaining child coordinates are independent linear forms on
the parent (see split in search/switch_parameter_transport.py).

The tall siblings R(m,m−1), R(m+1,m) transpose to W₋=R(m−1,m),
W₊=R(m,m+1). Both contain S=R(m,m), by dropping a row or padding a
zero. Suppose each extends S by one dimension and they differ. Then
their intersection is S. The shared equations are precisely S∩K.
Each side adds 1 + dim πS − dim πW equations by rank-nullity.
Equivalently the new vector supplies an equation iff its primitive
part can be cancelled by a square vector. If both add one, the domains
are incomparable. If just one does, that domain is strictly smaller.
If neither does, they coincide. Equal extensions give equal domains
directly. This test concerns the off-path sibling alone.

For a new equation E and shared equations C, its restriction to a
nonempty surviving fibre (z+D)∩ker C is constant iff E kills D∩ker C,
equivalently E|D is a row combination λC|D by the same kernel argument.
The constant is then (E−λC)z. Otherwise every field value occurs.
This distinguishes cancellation on reachable directions from cancellation
of primitive coordinates in the square.

Exact check from 6c43a36, same seed (126,8), suffix and path as Tuesday,
both exits at lengths 50 and 51. Dimensions of (S,W₋,W₊) are (4,5,5)
with distinct extensions. Primitive ranks are (4,4,4) at 50, so the two
domains are incomparable, and (3,4,3) at 51, giving strict nesting.
At 51 the pure root-4 forcing vector in W₊ gives E=4(v₂−v₃) on parent
moments. With C=2L for Tuesday's L, E−2C is constantly 2 on the repeat
line although C and E each vary. Thus the constant obstruction requires
tracking the reachable direction even with this simple border vector.

Run python3 -m search.sibling_border (Python 3.12.14 standard library,
about 0.16 s, deterministic). Direct tall projections check the dual
rows using the same recursive relations. Tuesday's exhaustive split
check also passed. Ordinary proof and finite calculation only. Latest
in-tree weekly review found was 12 December, no later review available.
[Lai–Sprang v1](https://arxiv.org/abs/2606.00633) abstract checked
30 December Sydney covers all odd characteristics and irreducible P.
This is auxiliary progress toward Δₚ=2N, with no uniform selector,
change to the r=1 comparison or binary frontier, or Lean claim.

## Tuesday 29 December 2026 (Sydney)

After the first two sibling tests at repeat 51, can a single homogeneous
functional of the eight incoming coordinates exclude both intact exits?
Use the coordinates immediately before the last split, in root order
1,2,3,4 for forcing and then moments. For each exit project the third
sibling's compatible lifts onto these coordinates, allowing all incoming
boundaries before intersecting with the reachable line.

The switch domain has dimension seven over F₅. Its annihilator is generated
by L = (3,0,0,2;4,1,4,1). The repeat domain has dimension six and is
contained in the switch domain. Thus L spans the common annihilator.
On the five reachable switch points L is constantly 3. On the repeat
line it takes every field value once. The repeat point
(0,0,2,0;4,4,1,1) therefore passes the switch equation. The additional row
(3,0,0,2;4,0,0,1) vanishes on the repeat domain and takes value 2 on its
whole reachable line. No common row annihilating both full domains excludes
both lines. This comparison concerns these incoming coordinates; it leaves
open joint obstructions using earlier split variables.

Lean theorem `affine_sibling_compatibility` in MergeResidual gives a
field-independent test. Write the last sibling equations as Ux = A(z+d),
where the reachable directions d form a subspace D. Reduce A modulo
the range of the free split map U, obtaining R. A continuation exists
exactly when Rz belongs to R(D). This keeps the affine origin and direction
together and permits singular split maps. The proof uses the existing
residual quotient lemma. The F₅ rank and evaluation data above are
computational, independent of the formal proof of this criterion.

Reproduce from e853646 with this change: `python3 -m search.third_sibling_covector`
(Python 3.12.14, 0.14 s, standard library, no random seed). Integer seed
(126,8), 51 repeats, two exits, unchanged suffix and row path (1,0,0)
from Monday. Twelve unit columns encode eight boundary and four split
coordinates. Direct enumeration of all 625 splits for each of ten
reachable points cross-checks elimination using primal membership in
the same recursive sibling relation. Prepared checker passed, including
exact dependency heads and imports. Guarded pinned Lean/Lake 4.35.0
`lake build FunctionFieldLittlewood.MergeResidual` compiled the module
in 4.3 s. Its theorem audit lists propext, Classical.choice and Quot.sound.
Latest in-tree literature checkpoint consulted on 29 December was
12 December (7dcc87d); its odd-characteristic and binary screening
decisions stand. Mathematical progress on the auxiliary selector problem:
the criterion is general, the exit comparison is confined to repeat 51,
and the all-phase existence step for Δₚ=2N remains open.

## Monday 28 December 2026 (Sydney)

For the two exits after 50 or 51 repeats from (126,8) over F₅, can changing
the local square alone repair the normalized continuation, or must the
other siblings change the boundary they supply? Use the intact endpoint
with the usual three suffix digits (0,1),(1,1),(1,1). Follow row parities
(1,0,0), imposing the omitted sibling at each step. This path was selected
from the eight depth-three paths because both exit demands are nonempty at
50 and its two squares have the same shift and consecutive sizes. No row
is deleted in forming the demands.

Write W for their common wide rectangle (t,n,n+1), with n the smaller
size. Both square relations lie in W: append a zero coefficient in the
smaller case and omit the last equation in the larger case. These
operations preserve the four forcing and four moment coordinates.

| Repeats | Exit | Successive normalized image sizes | Final demand (forcing; moments) | Membership in W / small square / large square |
| --- | --- | --- | --- | --- |
| 50 | (1,0) | 1,5,1 | (3,3,4,3;1,1,4,0) | no / no / no |
| 50 | (1,1) | 1,5,1 | (0,3,2,3;3,2,2,0) | yes / no / yes |
| 51 | either | 1,5,0 | empty | no demand reaches the test |

At 50 the row (0,1,4,2;2,0,1,0) annihilates W but pairs to 1 with the
switch demand. Consequently neither exchanging just the demand nor
exchanging just the square repairs the switch. Both changes are necessary
in this two-by-two comparison. At 51, even allowing an arbitrary terminal
relation on this path cannot repair either exit: the third off-path
constraint has already excluded all five inputs. This locates a different
obstruction from the disjoint lines in Sunday's row-deleted query.

**Mathematical progress on auxiliary sharpness**, exact for these two
lengths, exits, and the fixed suffix. The comparison does not yield an
all-phase selector or establish Δₚ=2N. For r=1 the previous single
primitive-root pivot still exhausts the nonempty equal-square line
case. No characteristic-two candidate or Lean theorem is asserted.

Run `python3 -m search.common_exit_rectangle` (Python 3.12.14,
standard library, 3.0 seconds, deterministic). Each path uses 13 columns:
one scale and four split parameters at each of three levels. Kernel
projection and exhaustive enumeration of the projected space give the
normalized demands. An independently integer-seeded exterior recurrence
checks all four adjacent relations at both lengths. The demand extraction
itself uses the root-coordinate recursion. Prepared runtime readiness passed.
The latest in-tree weekly checkpoint located was 12 December. Lai–Sprang
v1, checked 28 December Sydney, already proves failure for every
irreducible P over every field of odd characteristic. The binary screening
decisions in that checkpoint stand.
[Weekly review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
· [Primary paper](https://arxiv.org/abs/2606.00633v1)

## Sunday 27 December 2026 (Sydney)

Can the final off-path sibling repair a compatibility failure by changing
the split at a fixed incoming boundary? Retain Saturday's normalized F₅
path, row deletion and (1,1) exit. Let a,b be incoming forcing entries
two and three immediately before the fifth sibling test, and x,y the
outgoing chart coordinates of 26 December. All 25 incoming pairs occur
once. The outgoing image has 25 points at both lengths, but that total
conceals a change in how the previous merge works.

| Repeats | Exact fibre above (a,b), in F₅ | Consequence |
| --- | --- | --- |
| 50 | Empty unless b=1+3a. On that line x=1+2a and y is arbitrary. | Compatibility requires x=y=1. Exactly (a,b)=(0,1) can succeed, and there the final choice sets y=1. |
| 51 | Singleton (x,y)=(4+3a+4b,1+2a+4b). The linear part has determinant 4. | The common domain x=y=2 pulls back to (2,3). Its forced continuation leaves the two moment lines disjoint. |

Thus a last-sibling correction of both residuals from arbitrary inputs
already fails at length 50. The week's fixed scalar and single-coordinate
tests can be retired. A selector must account for which earlier boundaries
reach the sibling domain and which residuals can vary inside a fibre.
At r=1 the existing active nonsquare pivot exhausts the primitive roots
under the nonempty line hypotheses. At N=4 the other root still supplies
compatibility equations. Neither calculation supplies a uniform exit.

**Mathematical progress on the auxiliary finite problem.** These are exact
graphs of two prescribed merges. The independent exterior recurrence checks
only the terminal decisions. The graph extraction uses exhaustive arithmetic
in Python 3.12.14 (standard library, no randomness), all 625 four-moment
splits per reached boundary, from (126,8) with Saturday's suffix.
`python3 -m search.repeat_compatibility` took 4.90 s.
**Verification.** The prepared readiness checks and guarded
`lake build FunctionFieldLittlewood.RepeatCompatibility` passed with Lean
4.35.0. The build checks Saturday's compatibility theorems, while today's
graphs are computational. Challenge.lean:37 remains outside this argument.

The latest in-tree weekly literature review is dated 12 December. A later
completed review was unavailable in the checkout. Lai–Sprang v1, checked
27 December Sydney, covers every irreducible P over odd-characteristic
ground fields. This week's result concerns sharpness for their stream.
Both uniform Δₚ=2N and the project's characteristic-two target retain
their previous status. [Weekly checkpoint](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
· [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)

## Saturday 26 December 2026 (Sydney)

Do the two moment tests on the accepting (1,1) exit survive one further
repeat? From (126,8) append L repeats (1,1), the exit (1,1), then
(0,1),(1,1),(1,1). Normalize the terminal output to (1,0,0,0).
As in the 11 December wide test, delete the last row of the odd-child
square. From this rectangle take its wide child, then the inner path
(1,0,1). Exhausting the five off-path sibling constraints from the root
gives successive image sizes 1,1,5,25,25 at both lengths. Use h for
scale and x,y for the first two forcing entries of the innermost boundary.

| L | Compatibility on the reached plane over F₅ | Kernel in (x,y,h) |
| --- | --- | --- |
| 50 | In the even-minus-odd response, the third coordinate is x−h and the first minus third is y−h. Their vanishing makes all four moments match. | The line (h,h,h), rank 2. At h=1 the common split is (4,3,3,3). |
| 51 | The even domain requires y=2h, the odd domain y=3x+h. They meet at x=y=2h. There w₁+2w₄ must equal 4h on the even line and h on the odd line. | Zero, rank 3. Each sibling has solutions at the common domain point for h=1, but their lines are disjoint. |

The normalized charts are affine planes. All split equations are linear
before fixing h. Because the h=1 image is nonempty, its pairwise
differences give the entire h=0 fibre. The ranks above count constraints
after eliminating the moments and including the scale column.
Keeping the L=50 plane fixed and applying the L=51 siblings also gives
rank 3, by exact elimination. Independent exterior recurrence on the intact
terminal squares confirms acceptance at 50 and rejection at 51.

**Why one primitive root suffices to determine the two line parameters.**
At an odd start 2s+1 with identical child relations, let g=(e,o) be an
odd-row homogeneous split direction. The even-row test on Sg=(z·o,e),
with pointwise multiplication by the root, equals the odd-row test on g.
The forcing gains exactly the power of z between exponents s and s+1.
The map is invertible at nonzero roots. Thus if the odd direction space
is a line, the even direction space is its image under S. At any active
primitive root j the determinant of the two directions there is
eⱼ²−zⱼoⱼ². It is nonzero when zⱼ is nonsquare. Given points on both
fibres, this root fixes both coefficients in the difference of points.
The remaining roots give an exact test for a common split, even when an
individual moment coordinate vanishes. The two domain tests come first.
At L=51 the odd direction (3,3,2,1) maps to (4,3,3,3), three times
the even generator (3,1,1,1).

The general swap, transversality and remaining-root equivalence are
kernel-checked. The earlier prime-root nonsquare theorem supplies the
field condition when the root has the full two-primary order in Fₚ.
For r=1 there is only one primitive root, so on this *same-relation,
nonempty line* case the pivot exhausts the free root coordinates.
For N=4 one other primitive root supplies two residuals. A proof of
uniform Δₚ=2N still needs a reachable exit satisfying the domains and
these residuals. [Lean statements](FunctionFieldLittlewood/RepeatCompatibility.lean)

**Verification.** Python 3.12.14, standard library, no random seed.
`python3 -m search.repeat_compatibility` (2.73 s) enumerates all 625
splits per incoming boundary. It checks the complete charts, both square
row bases, and independent terminal decisions. Lean starts from those
charts and row spaces to derive both sibling responses and the projected
kernels. Extraction of the finite data from the infinite stream was
computational. The guarded default `lake build` (11.21 s) passed with the
prepared Lean 4.35.0 and mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
All seven new theorem audits list only propext, Classical.choice and
Quot.sound. Challenge.lean:37 still contains its separate placeholder.
[Exact replay](search/repeat_compatibility.py)

**Literature scope.** The latest accessible in-tree weekly checkpoint
was 12 December. The 19 December scheduled review has no retrievable
result in its run history. On 26 December Sydney we checked three primary sources.
Lai–Sprang v1 (30 May) proves the positive lower bound for every
irreducible P over every odd-characteristic field. Shallit–Shallit v3
(16 December), §5, works with integer coefficients over the rationals.
Badziahin–Pavlenkov–Zorin v1 (22 August) assumes a nonempty exceptional
set for its arbitrary-q metric conclusion. This run advances the
auxiliary odd-prime selector and supplies no characteristic-two
construction. [Weekly checkpoint](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
· [Lai–Sprang, Theorem 1.2](https://arxiv.org/html/2606.00633v1)
· [Shallit–Shallit, §5](https://arxiv.org/html/2612.10148v3#S5)
· [Badziahin–Pavlenkov–Zorin](https://arxiv.org/abs/2608.22078v1)

## Friday 25 December 2026 (Sydney)

Can the 24 December first-minus-third discrepancy be derived before fixing
the reachable boundary, then transported through both exits and repeat phases?
For the (126,8) F₅ family let b be the eight forcing/output entries on
the (1,0,1) inner path and w the four shared moments. At L=50, on both
exits, the pulled-back even and odd sibling equations respectively imply
w₁−w₃ = −A·b and −B·b, with A=(2,3,3,2,0,2,3,0) and
B=(2,4,1,3,2,4,4,2). To derive each identity, substitute the twelve
coordinate units into the parity split and pair their images with each
child annihilator row. Appending (A,1,0,4,0) or (B,1,0,4,0) leaves the
corresponding row space unchanged. Thus every allowed moment obeys its
equation at every boundary. The switch singleton gives 1 and 4.

On exit (1,1) at L=50 the normalized outer square fixes the wide input
(0,2,3,3;4,4,1,4). Exhausting the three off-path sibling constraints
leaves 25 boundaries. Both final siblings have moment coefficient rank
four, so each forces a unique moment for each boundary. The scalar agrees
on five boundaries. All four moments agree on just (1,1,1,3;2,4,4,1).
This gives four reachable false positives even though the same boundary
laws hold on both exits.

On exit (1,0), homogeneous moment directions at (length, parity) =
(50,odd), (51,even), (51,odd), (52,odd) include respectively
(1,1,1,1), (3,1,1,1), (3,3,2,1), (3,3,0,1). These span F₅⁴.
A linear scalar constant on each nonempty sibling fibre must kill each
homogeneous direction of that sibling. Thus no fixed nonzero scalar is
constant on all these sibling geometries. This obstruction concerns
constancy, not all tests using projections or phase-dependent covectors.

Reproduce with Python 3.12.14 from the project root:
`python3 -m search.sibling_scalar_transport` (under one second, standard
library, no seed). Each direction is checked by primal membership using
the same recursive relations. The other exit exhausts all 625 split choices
per boundary and all 625 moment vectors for each final boundary.
`python3 -m search.forced_grandchildren` and
`python3 -m search.reachable_switch` replay the two starting controls.
Mathematical progress on the auxiliary F₅ sharpness question through exact
finite obstructions. No uniform bound or new Lean theorem follows.

The latest in-repository weekly human-literature checkpoint found was
12 December. [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1), checked
25 December Sydney, proves failure for every irreducible P over fields of
odd characteristic. This experiment tests local compatibility for their
stream. It gives no characteristic-two or new r=1 conclusion.

## Thursday 24 December 2026 (Sydney)

On the normalized F₅ 50-repeat exit, does matching moments one and three
admit a false positive on the full reachable boundary? No. After imposing
the outer square and three siblings, the full eight-coordinate image is
the singleton (2,2,3,2; 2,0,2,4), in forcing/output order. The even moment
is (2,0,1,1); the odd moments are (t,2+t,1+t,1+t). Every individual
coordinate can match, but first minus third is 1 on the even point and
−1 on the odd line. Both the two- and four-moment tests reject.

Reproduce with `python3 -m search.forced_grandchildren` (exhausts the
outer square splits) and `python3 -m search.reachable_switch` (under one
second each). The latter takes a kernel in 13 variables over F₅, projects
the lifts to the scale and all eight coordinates, then tests all 625
moment vectors per child. A separate primal replay started from the forced
wide query and enumerated each sibling split in path order (1,0,1);
the successive boundary sets had sizes 1,5,1 and the same final point
modulo five. Both routes use the same recursive child relations. No seed.

The guarded Lean 4.35.0 build of FunctionFieldLittlewood.MergeResidual
passed with the prepared pinned runtime. `reachable_switch_pair` proves
from the reduced coordinate formulas that either selected coordinate can
match separately at every scale, and the pair matches exactly at scale
zero. Axiom audit: propext, Classical.choice, Quot.sound. The boundary
and fibre computations are external to Lean. Challenge.lean:37 remains
unfinished. Mathematical progress on this auxiliary exit only. No uniform
upper bound, new r=1 result or characteristic-two conclusion follows.

Consulted the 12 December in-repository literature checkpoint; the full
weekly output was unavailable. [Lai–Sprang v1, 30 May 2026](https://arxiv.org/abs/2606.00633v1)
was checked 24 December Sydney; its odd-characteristic failure theorem
already covers this field. This local test concerns the separate sharp
constant question.

## Wednesday 23 December 2026 (Sydney)

Does the preceding merge force the perturbation s to vanish on the 22 December
plane? On the 50-repeat (126,8) switch over F₅, follow parities (1,0,1)
inside the wide child. Omit the final switch equations and impose the sibling
relations. Already the nearest sibling, with the inherited wide boundary map,
cuts the plane to h=0. All three siblings together still permit every s when
outer parameters are free. On the recorded outer ray
(x,y,v) = x·(1,2,3,4,2,0), their intersection projects exactly to
(h,s)=(0,2x). Thus for x=1 the perturbation survives all three siblings.
Imposing the outer square as well forces x=h=s=0. The normalized reachable
input set misses the entire test plane. Inferring sufficiency of the two
projected moments from s=0 here would be vacuous.

Exact computational result for one endpoint and exit. The 24 coordinates
are four outer split variables, six outer parameters, three four-coordinate
splits, and h,s. Pull back each sibling annihilator and project its kernel.
An explicit normalized lift has outer split (3,1,2,1), then (1,1,4,4)
and two zero splits. Direct primal span membership verifies each sibling.
The outer-square exclusion uses the whole lift space. The prior exhaustive
square regression independently recovers its unique split (3,1,0,4).

Reproduce with python3 -m search.switch_plane_preimage (0.10 s),
python3 -m search.forced_grandchildren (0.15 s) and
python3 -m search.switch_probe_plane (0.82 s). Deterministic exact arithmetic,
no seed. Prepared theorem-prover pin and import checks passed. No Lean source
changed or new proof claimed. Challenge.lean:37 remains unfinished.
Consulted the 12 December in-repository weekly review; full weekly automated
output unavailable. [Lai–Sprang v1, 30 May 2026](https://arxiv.org/abs/2606.00633v1)
already establishes failure for every irreducible P(t) in odd characteristic.
This local calculation leaves the uniform bound, r=1 comparison and
characteristic-two programme open at their previous status.

## Tuesday 22 December 2026 (Sydney)

Does the {1,3} shared-moment test decide compatibility on the whole
forcing/output space? Already at the 50-repeat switch from (126,8),
it accepts a full plane whose compatible inputs form only a line.
Write the input as forcing (h+s,h,0,0), output (0,0,−h,0), over F₅.
The even fibre is the point (−h+2s,4s,h+4s,h+2s). The odd fibre is
(−2h+t,−h+3s+t,2s+t,4s+t) as t varies. Both selected coordinates match
at t=h+2s. Matching coordinate four then requires 4s=0, hence s=0,
which also suffices. Thus projection forgets precisely one independent
compatibility condition on this plane. This obstructs extending the
normalized-probe test without controlling its admissible perturbations.

The two formulas follow by linearity from the even point and odd line at
(h,s)=(1,0) and (0,1); the common odd direction is (1,1,1,1).
Independent of this interpolation, `python3 -m search.switch_probe_plane`
checks both formulas against primal child basis membership for all 25
inputs and all 625 free tuples per child (0.61 s, standard library, no seed).
Uses the existing endpoint, split and exact boundary recurrence.
`switch_probe_plane` in MergeResidual formalises elimination of these
reduced equations. Extraction from the recursive child spaces remains
computational. Build target: `lake build FunctionFieldLittlewood.MergeResidual`
under prepared Lean 4.35.0, unchanged manifest and guarded runner.

Mathematical progress on the auxiliary odd-prime selector only. No
terminal acceptance or uniform Δ bound follows. The r=1 comparison and
characteristic-two roadmap remain as previously recorded. Latest weekly
review found in the repository: 12 December. [Lai–Sprang v1, 30 May
2026](https://arxiv.org/abs/2606.00633v1), accessed 22 December Sydney,
concerns odd characteristic; the present computation studies its specific stream.

## Monday 21 December 2026 (Sydney)

Can the two child fibres for the normalized 19 December probe be matched
using only their fourth coordinate throughout the F₅ repeat cycle from
(126,8)? No. After 52 repeats and the switch, the even child forces
(3,4,4,4). The odd child's whole line is (a,a−1,1,2a+2). Its fourth
coordinate agrees at a=1, but its third is always 1. This retires the
single-coordinate explanation beyond the fixed 50-repeat pair.

For this probe the inclusion-minimal coordinate sets that decide joint
membership across **both exits and every prefix length L≥50** are
{1,3}, {1,4}, and {2,3,4}, numbered in split order. Here a set decides
membership when the projections of the two child fibres intersect exactly
when the fibres intersect. This is an exact finite-state computation
with a periodicity argument. It does not determine terminal acceptance.

Indeed put A=127·2^(L−2), B=9·2^(L−2). Substituting the four suffix
digits and row path 1,0,1 into the integer half-size formulas of
`split` gives child shapes (A+1,B,B) on both even branches and the
repeat odd branch, and (A+1,B−1,B) on the switch odd branch. The local
parent shift is 1 mod 8, so the split map is constant for each parity.
These child relations are components of the correlated state at prefix
L−2, whose q=A−1 and k=B−1. The complete state and phase coincide at
48 and 63 and the repeat transition is deterministic. Thus 50 through
64 cover every subsequent case. For each exit and phase the script tests
all 625 tuples against both annihilators and checks every nonempty subset
of coordinates. At L=52 it also checks primal membership by adjoining
each point to the canonical child basis.

Reproduce with `python3 -m search.probe_coordinate_screen` (0.33 s),
`python3 -m search.repeated_ray_cycle` and `python3 -m search.probe_split`
(under 5 s combined). Python standard library, no random seeds. These
calculations reuse the exact boundary recurrence. They give no uniform
odd-prime sharpness result, Lean theorem, r=1 change or binary result.
Latest in-repository weekly review is dated 12 December. Checked the
odd-characteristic scope of [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)
on 21 December Sydney. No new characteristic-two candidate was used.

## Saturday 19 December 2026 (Sydney)

Does the odd-sibling probe fail at the matched repeat inside one child,
or only when the preceding parity merge identifies their free moments?
Use the exact 18 December endpoint pair and row path 1,0,1. In root
order 1,2,3,4 the probe has forcing (1,1,0,0) and output (0,0,4,0).
For amplitude h, row reduction over F₅ gives these complete fibres in
the four free coordinates of `split`:

- At both endpoints the even child forces (−h,0,h,h).
- At the switch the odd child allows (t−2h,t−h,t,t) for arbitrary t.
- At the repeat the odd child forces (−3h,−2h,−h,−h).

The switch accepts uniquely at t=h. The repeat children are individually
feasible but their fourth coordinates force h=−h, excluding every nonzero
probe. This locates the obstruction one merge earlier than the parent
membership test. In Lean, `TargetPreimage.probe_split_transport` proves
the two compatibility equivalences from these coordinate forms over any
field with 2 ≠ 0. Extraction of the forms at the two actual endpoints is
exact Python linear algebra, outside the Lean theorem.

Reproduce with `python3 -m search.probe_split` (standard library, 0.17 s,
deterministic). Start at (126,8), 50 repeats, then switch or repeat,
followed by (0,1),(1,1),(1,1). The script projects the full grandchild
annihilators onto four free coordinates and the probe amplitude. It also
checks primal span membership for every normalized tuple in F₅⁴ using
the same recursive relations. Built `FunctionFieldLittlewood.MergeResidual`
with the prepared pinned Lean 4.35.0 and guarded Lake runner.

Consulted the [12 December weekly review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
and verified the odd-characteristic scope of [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)
on 19 December Sydney. This local result concerns their odd-characteristic
example. The uniform Δₚ=2N target, r=1 comparison and characteristic-two
frontier retain their previous status.

## Friday 18 December 2026 (Sydney)

At the 00/01 sibling merge below the fixed switch's odd summand, does
the shared moment covector determine root-one detection? Write h for
the even child's four coefficients on the free split moments in
`split` order. The odd child's restriction is −h. For every compatible
decomposition at this geometry with zero parent root-one coefficient,
the even coefficient is h₂+h₃. Thus detection is equivalent to
h₂+h₃ ≠ 0. This is an auxiliary F₅ statement for the known odd-characteristic
example, with no change to the uniform Δₚ target or the r=1 comparison.

Proof at these endpoints: project each entire child annihilator to
(its own four shared coefficients, its root-one coefficient A).
For the switch odd child a reduced basis is (10020,01021,00131),
so every row satisfies A=h₂+h₃ in its own shared coordinates.
The parent root-one forcing maps with coefficient +1 on both branches.
Its zero pairing forces opposite child coefficients, giving the stated
even formula. In the normalized decomposition the even h=(1,0,4,4)
gives 4, and its sibling gives 1. The switch even image is the full
five-space, so the even relation alone cannot imply the criterion.

At the matched repeat both images contain (0,0,0,0,1). One can vary
the two root-one coefficients oppositely while fixing both shared
restrictions and their parent root-one sum. Other parent coordinates
may change. Shared restrictions alone therefore cannot yield the same
detection rule there.

Reproduce with `python3 -m search.sibling_moment_detection` and
`python3 -m search.odd_switch_detection` (Python standard library,
under one second each, deterministic, no seeds). Start at (126,8),
50 repeats, then the switch or repeat digit, (0,1),(1,1),(1,1).
Use the same rectangular wide shape and row-parity path 1,0 as on
17 December. Exact row reduction computes the complete projected
spaces. A primal membership check of the root-one unit minus free
columns two and three verifies the dual identity in the same recursive
boundary model. These are finite linear-algebra certificates.
Consulted the [12 December review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
and [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1), accessed
18 December Sydney. Their result covers every irreducible P in odd
characteristic. The characteristic-two frontier was not investigated.

## Thursday 17 December 2026 (Sydney)

Where does the fixed switch's odd summand first detect X=x−y?
Hold all free split moments and other input parameters fixed.
The incoming 2X at root −1 becomes −2X at root 1 on the odd branch.
Every subsequent parity step leaves that perturbation at root 1 with
the same amplitude. In Lean, `TargetPreimage.forcingPath_neg_pairing`
proves the arbitrary-path pairing formula over a field: the terminal row
contributes its root-one coefficient times the incoming amplitude times
the sign of the first parity. The path uses identical feedback in both
evaluations. This follows by induction using the existing single-axis
transport identity. It supplies the transport half of a detection criterion;
it does not specify which child covectors lift the normalized query.

At the 16 December F₅ geometry the odd summand has coefficient zero,
as do its two children. In even-first order its four grandchildren have
root-one coefficients (4,1,0,0). Hence the first detection occurs at
suffixes 00 and 01 below the odd summand, with opposite contributions
2X and 3X. Their parent loses the signal by cancellation. This rules out
permanent X-independence on that subtree.

Exact deterministic replay: start (126,8), fifty (1,1) digits and then
(1,0),(0,1),(1,1),(1,1), with endpoint and rectangular boundary conventions
from the 16 December replay. `python3 -m search.odd_switch_detection`
(0.20 s, standard library) enumerated each raw annihilator and checked
injectivity of its pullback and uniqueness of each sibling decomposition
in the unrestricted forcing/output and shared-moment variables. The initial
odd row is lifted using the original parameter substitution. Direct propagation
of the X column through the split formula independently checks the signs;
both row and column calculations use the existing recursive model.
Replayed `python3 -m search.switch_parameter_transport` for the parent.
Only the forcing-path formula is kernel-checked. The guarded Lean 4.35.0
`lake build FunctionFieldLittlewood.MergeResidual` passed and axiom audits
of both path lemmas returned propext, Classical.choice and Quot.sound.

Mathematical progress on auxiliary transport for the known odd-characteristic
counterexample. The result gives neither a uniform Δₚ upper bound nor a
characteristic-two construction; the r=1 comparison remains as before.
Consulted the [12 December review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint).
Lai–Sprang's odd-characteristic theorem applies to every irreducible P.
[Lai–Sprang v1, accessed 17 December Sydney](https://arxiv.org/abs/2606.00633v1).

## Wednesday 16 December 2026 (Sydney)

Does the odd switch covector's zero parameter term survive the preceding
parity merge? At the fixed F₅ switch it splits uniquely into opposite
nonzero output functionals. In the 14 December notation put X=x−y,
S=v₁+v₂+v₃+v₄ and D=−v₁+v₂+v₃−v₄. In row-parity order the four parameter
terms are

| parent summand | even row | odd row |
|---|---|---|
| even | 3X+S | 3X+2S |
| odd | D | −D |

Consequently the four terms together have parameter rank three. Subtracting
the even entries recovers S, then either even entry gives X, and the odd
entry gives D. These three independent functionals are an exact quotient
for these four terms. At the prescribed switch output (3,4,2,0), D=3.
Discarding output dependence on the odd branch loses information even on
the actual fibre. Forcing dependence still lies on the even branch here.

There is also an all-depth upper bound for this fixed starting substitution.
Before the first split, the parameters enter forcing only through 2X and
the output only through 3(v₁+v₄) and 3(v₂+v₃). The latter two sums are
equivalent to (S,D) since 2 is invertible. Every further parity substitution
is linear in these input coordinates and newly free moments. Induction
therefore bounds the parameter rank by three at every depth with these
free coordinates. The four rows above attain this bound. This factorization
does not assert that all three directions survive each subsequent projection.

To check uniqueness, keep the eight previous moment variables and four new
primitive half moments. For the even parent, the two moment restrictions
have ranks 4 and 4 with combined rank 8. For the odd parent the ranks are
4 and 3 with combined rank 7. Each separate rank equals its raw annihilator
dimension. Thus the restrictions are injective with disjoint images in both
cases, so specialization cannot move a parameter contribution between sides.
Enumeration of the two finite row spaces recovers each prescribed row's
unique decomposition. No assumption on eigenlines is needed.

Deterministic F₅ replay: seed (126,8), fifty (1,1) digits, then (1,0),
(0,1),(1,1),(1,1). Same wide geometry and row/column endpoints as on
14 December. Ran `python3 -m search.switch_parameter_transport` (0.13 s,
Python 3.12.14 standard library) and `python3 -m search.switch_moment_law`.
Eliminating the newest four moments recovers the entire previous child row
space on each side using the earlier substitution implementation. Both
calculations use the recursive boundary engine. No endpoint Hankel
elimination, new Lean proof, or sampling.

Mathematical progress on the auxiliary switch obstruction at one geometry.
The rank-three quotient concerns the four normalized summands only.
Uniform Δₚ=2N and transport along arbitrary prefixes remain open here.
The r=1 Adiceam–Badziahin comparison is unaffected. Consulted the
[12 December literature review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint).
Odd-characteristic failure for every irreducible P is already proved.
[Lai–Sprang v1, accessed 16 December Sydney](https://arxiv.org/abs/2606.00633v1).

## Tuesday 15 December 2026 (Sydney)

Can specializing away the six forcing/output parameters obscure a second
decomposition of the normalized switch row? In
`TargetPreimage.unique_moment_lift_iff`, let e and o restrict the two full
child row spaces to covectors on the moment variables. For any chosen pair
(a,b), its sum e(a)+o(b) has a unique lift exactly when each restriction
is injective and their images intersect trivially. The forward direction
translates any cancelling pair by (a,b), so uniqueness even at one
attained row detects both kinds of ambiguity. This applies over every
field, including to zero parameter values. It concerns the linear moment
coefficients of specialized affine equations.

At Monday's fixed switch the raw annihilator basis sizes, full substituted
row ranks, and moment-only ranks are respectively (4,4,4) and (3,3,3).
Measured by applying `basis` over F₅ to the full and first-eight columns
constructed by `search.switch_moment_law`. The combined moment rank is 7.
Thus at this geometry even the raw child row in each annihilator is
determined by the normalized moment equation. This last application uses
exact Python ranks; the general equivalence alone is kernel-checked.

Replayed `python3 -m search.switch_moment_law` (0.13 s, no random seed,
same single switch and repeat inputs as 14 December). Prepared Lean 4.35.0
passed readiness; guarded `lake build FunctionFieldLittlewood.ProjectedCovectors`
built the changed module in 3.7 s. A fresh import and `#print axioms`
reported propext, Classical.choice and Quot.sound. Pins unchanged.
The 12 December weekly human-literature checkpoint applies.
[Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1), accessed 15 December
Sydney, establishes odd-characteristic failure; this lemma verifies a
criterion for the auxiliary sharpness argument. The parameter dependence
one merge earlier and the uniform Δₚ bound remain unresolved.

## Monday 14 December 2026 (Sydney)

**Which shared moment must a switch certificate transport?** At the fixed
F₅ switch geometry from 13 December, allow both primitive forcing amplitudes
x,y and all four prescribed outputs v to vary. The projection of the wide
grandchild onto (b,x,y,v) is *exactly* the hyperplane

    b + x − y + 3(v₁ + v₂ + v₃ + v₄) = 0.

Thus every forcing/output choice is feasible in this wide relation, and
determines b. At the repeat the projection is the whole seven-dimensional
space. There every b is feasible for every forcing/output choice. This is a
statement about the wide relation alone; the sibling must still agree on
the full split. For the actual switch the formula gives 4 and the square
requires 1, recovering the contradiction.

The switch has a unique pair of substituted child rows giving the displayed
equation. In the variable order (a,b,c,d | e,f,g,h | x,y,v₁,v₂,v₃,v₄),
the even summand is (3,3,0,0 | 4,4,4,2 | 1,4,3,3,3,3); the odd summand
is (2,3,0,0 | 1,1,1,3 | 0,0,0,0,0,0). Thus only the even child supplies
the parameter dependence. For uniqueness after specialization, the two
row spaces on the eight moment variables have dimensions 4 and 3 and
their sum has dimension 7. Two decompositions would differ by an element
of their zero intersection. This identifies the normalized shared
functional to transport, including which side carries its forced value.

Exact elimination with the same zero-based endpoint and parity conventions
as 13 December, seed (126,8), 50 repeats, switch or repeat, suffix
(0,1),(1,1),(1,1). Ran `python3 -m search.switch_moment_law` (0.12 s,
Python standard library, deterministic). Compared the entire projected
row space with substitution into the unsplit wide relation; these checks
share the recursive relation engine. Reran `search.wide_child_forcing`
and `search.forced_grandchildren` as modules. No direct Hankel computation
at these endpoints. Exact fixed-geometry linear algebra, no Lean result
or implication for all path lengths or primes. The settled r=1 comparison
is unchanged.

The 12 December weekly literature review remains the screening reference.
[Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1), checked 14 December
Sydney, proves failure for irreducible P over every ground field of odd
characteristic. The calculation concerns auxiliary sharpness for its stream.
No new characteristic-two candidate was proposed.

## Sunday 13 December 2026 (Sydney)

Does a single parity child of the wide grandchild determine the even-half
root-3 moment b? On the rejecting F₅ switch each child separately admits
**every** outer split (a,b,c,d). Thus even the full separate projections
lose the obstruction. Requiring the same four inner primitive moments gives
a+d+3=0, b+1=0 and c+3d=0. This forces b=4, incompatible with the square's
b=1. On the repeat the even child alone imposes a+b+3c+3d=0, the odd
child admits every split, and together they impose a+2d+3=b+d=c+4=0.
The square split (4,1,1,4) satisfies these three equations.

A criterion for a preceding digit follows by eliminating only the shared
inner moments. Write its two substituted equations as
A_i z+B_i h+g_i=0, with outer split z, inner split h, and prescribed
forcing and output incorporated in g_i. On a nonempty fibre, coordinate
b has a constant value exactly when there are child row multipliers l_i
with sum l_i B_i=0 and sum l_i A_i equal to the b-coordinate covector.
Then b equals minus the sum of l_i g_i. Indeed constancy is annihilation
of the homogeneous kernel in (z,h), whose annihilator is the stacked row
space. This proves the criterion over any field for these affine systems.
At the switch any certificate must use a **nonzero shared covector**
l_0 B_0 = −l_1 B_1: otherwise each multiplier separately eliminates h,
and its projected equation vanishes identically by the two full projections.
Thus the next transport calculation can be restricted to the intersection
of the two inner row spaces. Necessity of nonzero cancellation here is an
exact finite result; its persistence along longer paths is unknown.

Replay from the repository root: `python3 -m search.wide_child_forcing`
(0.12 s, Python standard library, no seed). Uses the two fixed paths from
Saturday, both row parities, exact row elimination and all 625 outer splits
per projection. Inner variables are eliminated existentially; forcing,
feedback and prescribed nonprimitive moments are retained. The combined
sets reproduce Saturday's split enumeration using one more parity step.
Reran `search.forced_grandchildren`, `search.forced_quotient` and
`search.separating_suffix` as modules, including the independent exterior
parent decisions. The r=1 F₃ control at (t,m,n)=(2,2,2) agreed between
direct and recursive terminal tests. No independent direct Hankel readback
at these huge endpoints or new Lean theorem is claimed.

**Weekly assessment.** Mathematical progress on auxiliary odd-prime
sharpness: the switch contradiction survives projection only if the
children share inner moments. Neither uniform attainment nor the
characteristic-two frontier was resolved. The [12 December weekly
review](results/2026-11-06-literature-review.md#12-december-2026-sydney-checkpoint)
supersedes Saturday's literature pointer. [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)
proves odd-characteristic failure for every irreducible P; the review
excludes the two direct binary reductions of [Shallit–Shallit
v2](https://arxiv.org/abs/2612.10148v2) by their at-most-quadratic
generating series. Both primary records accessed 13 December Sydney.
No binary search or new main-conjecture claim.

## Saturday 12 December 2026 (Sydney)

At the forced switch query of 11 December, neither grandchild rejects
individually. Their projections onto the even-half moment at root 3 are
the distinct singletons {1} and {4} in F₅. The repeat has a common split.
This localizes the coupled obstruction one digit deeper.

Lean theorem `TargetPreimage.odd_wide_opposite_forcing_iff` pulls opposite-root
forcing through an odd-start 2k by 2k+1 window. On their common square fibre
the square grandchild sees x+y and the wide grandchild sees z(x−y), before
feedback. The output fixes the even and root-weighted odd moments on each square fibre.
The result includes the r=1 opposite pair and assumes no nonsingular block.
The targeted guarded Lean 4.35.0 build of FunctionFieldLittlewood.MergeResidual
compiled the module in 3.2 s. Its new theorem uses propext, Classical.choice
and Quot.sound. The checkout's Challenge placeholder is independent of it.

For the Friday endpoint, use ascending root order (1,2,3,4) and let
(a,b,c,d) denote the primitive even and odd moments at roots 2 and 3.
On the switch, the square forces (3,1,0,4). Its first and fourth reduced
annihilator equations after substitution have left sides 4+4a+4b and
1+2a+3b. Twice the fourth minus the first forces b=1. The wide grandchild's
second and third left sides are 1+b+3c+4d and 2c+d. Subtracting four times
the third from the second forces b=4. On the repeat the unique square
split (4,1,1,4) belongs to the wide grandchild's affine line.

`python3 -m search.forced_grandchildren` exhausts the 625 inner splits on
each of the two fixed paths (0.20 s, standard library, exact F₅, no seed).
The recursive relations supply the child spaces. The huge endpoint spaces
have not been independently kernel-checked. Friday's
`python3 -m search.forced_quotient` (0.20 s) verifies the outer inputs;
`python3 -m search.separating_suffix` (2.28 s) independently confirms the
full parent decisions by exterior recurrence.

Mathematical progress on auxiliary sharpness for the odd-characteristic
example. Uniform Δ_p=2N and the characteristic-two construction remain
unsettled here. The latest weekly handoff found in the checkout remains
[21 November](results/2026-11-22-split-lines.md). Accessed 12 December Sydney:
[Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1) covers arbitrary
irreducible P over odd-characteristic fields.
[Badziahin–Pavlenkov–Zorin v1](https://arxiv.org/abs/2608.22078v1)
requires nonemptiness of the exceptional set for its characteristic-two result.

## Friday 11 December 2026 (Sydney)

The normalized impulse decides all forced wide queries when it exists. Both
separator children have full two-root projections, which rule out that
impulse. The rejecting sibling split fails even with the final row removed.
Next pull the coupled wide annihilators back along the preceding digit at
the actual primitive forcing. [Proof and replay](results/2026-12-11-forced-quotient.md)

## Thursday, 10 December 2026 (Sydney)

**Mathematical progress on auxiliary sharpness.** A feasible external
terminal query at the 9 December repeat has nonzero residual because
its shift is even and its square size odd. At the reachable F₅ repeat
(start 2005, size 259) the residual is 4 in the normalized stream. Either
parity child's root-1 forcing can vanish separately, and their sum is 3.

For an even shift and 2k retained rows, all feasible single-root
preimages P_z give the same polynomial (X−z)P_z/ρ_z. Dividing it by
X−w and testing the first row now decides feasibility at *every* N-th root w.
A feasible negative-root query fixes both child amplitudes of a normalized
adjoint. An infeasible one permits every pair with the prescribed sum.
The new Lean results include the deleted-row pairing, the full adjoint
value criterion and the single-row equivalence. Direct checks include
both types of split, a two-root F₅ window and an odd-shift accepting control.

The remaining question is transport of actual forced child queries into an
odd-shift accepting parent. Uniform Δₚ=2N and a characteristic-two
construction remain unresolved. [Proofs, hypotheses, input ranges and verification](results/2026-12-10-parity-residual.md)

## Wednesday, 9 December 2026 (Sydney)

**Mathematical progress on auxiliary sharpness.** After a (1,1) repeat,
every feasible query has exactly one class in the relaxed inner square
plane, over every odd prime field. Unwinding the two parity splits
identifies the relaxation with deletion of the last outer Hankel row.
The remaining consecutive rows and all root moments determine the full
coefficient vector by Lai–Sprang Proposition 2.3. The class coordinates
are the penultimate coefficient and the omitted-row residual. Acceptance
requires a feasible query with residual zero.

The (0,1) digit instead deletes row n−3. At start and size 11, a
zero-moment vector supported in its Hankel output only at row 8 gives
multiple classes in characteristics 3 and 5. Three integer minors and
the degree bound exclude every other odd prime at this state. More
generally, ambiguity occurs exactly when every adjoint square solution
has coefficient zero at the deleted row index. The proof gives the
feasible domain in both cases.

Direct root-sum systems checked the whole F₅ query/class graph at
both digits from the same predecessor and at two singular repeats.
These are ordinary proofs and exact certificates. The uniform Δₚ=2N
target and characteristic-two construction remain unresolved by this work.
[Derivation, input ranges, source dates and commands](results/2026-12-09-punctured-square.md)

## Tuesday, 8 December 2026 (Sydney)

**Auxiliary mathematical progress.** The 3 December rejection on S with
forcing 3 and output 3400 survives the wide-child test as a feasible square
class. That class misses the actual square line. With forcing 4 and output
3440 the wide child selects a class on the line. On P both queries already
have empty class sets before imposing the wide child.

The exact calculation uses the same two reachable states as 3 December.
Write the outer query as `(c,v₁,v₂,v₃,v₄)` with forcing at root 3. The
square at shift `2s+1` splits into tall and wide rectangles at `s+1`.
At these particular endpoints `s` and `k` are odd. The tall rectangle
therefore has an **even** start `2b=s+1`. Its children are the large
square at `b` and a tall rectangle at `b+1`. Let T be the tall rectangle
at `b`, obtained by deleting the large square's last column. Relax the
square from its actual line in T^ω/T to the whole plane. In the echelon
remainder modulo T, take the input and output at root 1 as plane coordinates.

Imposing the outer wide child on the common split gives the following
whole query domains and their unique classes over F₅. Each row allows
all values of its displayed parameters.

| Path | Feasible query | Forced class | Actual square line |
|---|---|---|---|
| P | (c,a,c+2a,3a,c+4a) | (c,2c+a) | span(1,3) |
| S | (c,a,d,4c+2a+3d,2a+d) | (c,c+4a+d) | span(1,0) |

For both named queries on S the classes before imposing the wide
child are all `(c,y)`, y∈F₅. Afterward they are respectively (3,4)
and (4,0). The former selects span(1,3), the latter span(1,0).
As a direct rejection certificate on the actual odd parent, take tall
and wide annihilators `(0112,1233)` and `(0414,1414)` in root order
1,2,3,4, input first. Both inner moment identities hold with output
row 1400. Their forcing coefficient is 4, giving the normalized query
row `4c+v₁+4v₂`. It evaluates to 1 on the rejected query and to 0
on the accepted one. The common split (0,4,2,1) verifies acceptance.

**Lean proof.** For actual odd-start Hankel rectangles satisfying the
two stream recurrences and the squaring law `z(σq)=z(q)²`,
`relation_odd_projected_covectors_iff` proves that every row vanishing
on a linearly parametrized parent relation is a sum of matched child
rows with an output multiplier. Factor through the two child quotient
maps and the output error, then evaluate separately on the external
parameter and the independent inner even and odd moments. No rank
hypothesis enters. `no_odd_query_lift_iff_matched_separator` proves a
pointwise consequence. After restricting the common split to a linear
subspace W, a query has no lift exactly when some matched query row takes
value 1 there. W may be the preimage of the wide relation. This gives a
complete rejection criterion even with singular children and nonunique row
pairs. The specific F₅ rows and domains above were verified in Python.
[Lean source](FunctionFieldLittlewood/ProjectedCovectors.lean)

**Reproduction.** `python3 -m search.wide_square_classes` (3.6 s,
Python 3.12.14, standard library) eliminates the 21 coordinates of query
and inner/outer moments by exact arithmetic. It checks both projected
spaces by rebuilding the two merges for every one of the six square
lines with the other children fixed. Only the specified actual line
on each path is asserted to occur. A separate exterior recurrence in
periodic forcing/residue coordinates checks the child spaces, seeded
from the series through indices 144 and 80 inclusive. Paths P and S
start at (126,8) and (62,8). With R=(1,1), D=(0,1), and Z=(0,0),
their words are R⁵⁰ R D R R D and R⁶⁸ Z D D R R D. The prior primal
enumeration `python3 -m search.odd_axis_collision` (0.30 s) rechecks
both queries on each path. There is no random sampling or dense replay
at the large endpoint shifts. [Class calculation](search/wide_square_classes.py)

Guarded pinned `lake build` passed with Lean/Lake 4.35.0 and mathlib
`56a00585`. Fresh `#print axioms` for both theorems listed only
propext, Classical.choice and Quot.sound. The existing `Challenge.lean:37`
placeholder is outside those proofs. The latest in-tree weekly literature
handoff located was 21 November, with the detailed 13 November checkpoint.
Rechecked Lai–Sprang v1 (30 May 2026), Theorem 1.2 and Remark 1.3, on
8 December Sydney. They prove the positive lower bound for every irreducible
P over any odd-characteristic field and identify the r=1 comparison. Uniform
attainment Δₚ=2N and the characteristic-two frontier remain undecided here.
[Weekly handoff](results/2026-11-22-split-lines.md) · [Lai–Sprang v1](https://arxiv.org/html/2606.00633v1)

## Monday, 7 December 2026 (Sydney)

**Mathematical progress on auxiliary sharpness.** At the two original F₅
size-eight seeds the full tall split graph, phase and exact size agree.
One repeat sends them to different tall query hyperplanes. Writing M=Σzv_z,
the omitted square sibling selects c+2M=0 at q=62 and c+4M=0 at q=126.
For query (1,2,0,0,0), direct original-root Hankel readback gives a solution
at shift 127 and a dual contradiction at 255. The common map
(c,M) ↦ (3c+2M,4c+3M) explains how each square line selects its hyperplane.

At Sunday's depth-six P and S, query (0,1,4,0,0) requires the vertical
square line on both paths. Only P has it. The same test works when c=0
and v₁−v₄=−(v₂−v₃) is nonzero.
Both matched covector pairs and the independent exterior recurrence check
the child data. A quotient-space argument proves an ordinary converse to
the matched-row test, including singular children. Joint compatibility with the wide split remains open.
Exact ranges, proofs, reproduction, literature limits and scope are in
the [square-line calculation](results/2026-12-07-repeat-square-line.md).

## Sunday, 6 December 2026 (Sydney)

**Auxiliary mathematical result over F₅.** The complete tall compatibility
hyperplane and both residues (s,k) modulo 8 together fail to determine even
the next tall hyperplane under a repeat. On the two reachable paths P and S
from `search.tall_axis_response.run`, take six extra repeats after its depth
zero. Both states have residues (0,7) and normalized query annihilator
(0,1,3,2,4) in the order (c,v₁,v₂,v₃,v₄). One further repeat gives
(0,1,1,4,4) on P and (0,1,3,2,4) on S. Thus the successor query
(0,1,4,0,0) passes on P and fails on S (dot products 0 and 3).
This strengthens Friday’s exclusion of compression to c and Σ z v_z:
even retaining the whole current query hyperplane loses information.
At depth six, forcing query (1,0,0,0,0) has primitive splits
(3,1,2,1) and (4,3,1,1) respectively. This distinguishes the histories;
sufficiency of the split graph remains unresolved. All claims concern the
tall child. Joint acceptance still requires the wide child.

Reproduce from Friday’s published tree using its two exact endpoint seeds:
in `search/tall_axis_response.py:run` evaluate `response(engine,s,k)` at
depths 6 and 7 by iterating (s,k) ↦ (2s,2k+1). Its graph readback checks
linear elimination against enumeration on the same recursive rectangles.
In a separate deterministic scan of depths 0 through 39 inclusive on each
path, all 80 keys (s mod 8,k mod 8,full split graph) were distinct, so that
scan cannot test sufficiency of those keys. Python standard library,
exact arithmetic, no random seed, about one second. Reran
`python3 -m search.tall_axis_response` and
`python3 -m search.odd_axis_collision` (0.17 and 0.26 seconds).
Neither a dense replay at these shifts nor a new Lean theorem is claimed.

Weekly synthesis: the published work takes a marginal collision through
coupled rectangle membership to explicit tall equations. The two identical
current hyperplanes above rule out a deterministic update using that
observable and phase. This narrows a proof strategy for uniform Δₚ=2N;
it gives no new attainment or uniform bound. The r=1 comparison and the
characteristic-two construction target are unchanged. The latest in-tree
weekly human-literature handoff found was 21 November, with a detailed
13 November checkpoint. [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)
was rechecked 6 December Sydney: their theorem covers every irreducible P
over any odd-characteristic ground field. No fresh characteristic-two
frontier claim is made. The integration includes Saturday’s transport lemmas and the exact
matched child covectors for the depth-zero predecessors (commit `9d504d3`).

## Saturday, 5 December 2026 (Sydney)

**Auxiliary mathematical progress.** Can we derive the successor tall equation
from the original child rectangles and explain why its forcing coefficient
vanishes on S? For the repeat (s,k) ↦ (2s,2k+1), the tall rectangle at shift
2s+1 splits into the tall and large square at s+1. In
`MergeResidual.repeat_tall_three_mode_iff` (namespace `TargetPreimage`),
opposite input amplitudes x,y travel to their common square root-index as
x+y and z(x−y). The two children share the inner even/odd moments.
This equivalence needs the even/odd stream laws and injective root coordinates
compatible with squaring, and allows singular children.

Write (A,B) and (C,D) for child rows, input first. The Lean theorem
`mergeOdd_child_covectors` derives a successor row when both child rows
annihilate their relations and their even/odd feedback terms match the
pullback of one output functional. At the opposite pair the pulled-back
coefficients are A₄+2C₄ and A₄−2C₄ over F₅. Cancellation on both free
primitive inputs forces A₄=C₄=0. At the forcing axis the coefficient is
A₁+4C₁. These are different conditions.

Solving for *all* matching row pairs and external coefficients simultaneously
on the two 4 December prefixes gives a one-dimensional solution space each.
Normalized entries below use root order 1,2,3,4. The last column acts on
(c,v₁,v₂,v₃,v₄).

| State | Tall (A,B) | Square (C,D) | A₁+4C₁ mod 5 | Successor |
|---|---|---|---:|---|
| P | 4430,4040 | 3030,0130 | 1 | 11234 |
| S | 3140,0010 | 3020,4440 | 0 | 01324 |

Thus both child forcing contributions on S are nonzero and cancel. The
required child rows also have nonzero primitive input and output coordinates.
The matching test is sufficient in general. At these two endpoints its
result spans the full annihilator by comparison with the forward projection
and basis-combination readback. This comparison shares the recursive child
matrices. It leaves open whether another projected-state invariant determines
the same covectors, and whether a compatible wide split exists uniformly.

Reproduce with `python3 -m search.repeat_tall_covectors` (0.18 s, Python
standard library, deterministic exact linear algebra over F₅, no search
beyond P and S). Guarded pinned Lean/Lake 4.35.0 built
`FunctionFieldLittlewood.MergeResidual` (3.0 s for the module); axiom
readback of all three new public declarations uses only propext, Quot.sound
and, for the first two, Classical.choice. No reliance on Challenge.lean.
Latest in-tree weekly handoff located: [21 November](results/2026-11-22-split-lines.md),
with the 13 November detailed review. Rechecked
[Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1) on
5 December Sydney. Their lower bound for arbitrary odd-characteristic fields
and irreducible P is proved. This calculation concerns sharpness for that
stream; uniform attainment, the separate r=1 comparison and characteristic
two receive no new conclusion.

## Friday, 4 December 2026 (Sydney)

**Mathematical progress on auxiliary sharpness, exact over F₅.** Eliminate
the four unknown primitive moments from the tall rectangle at each 3 December
collision state, and ask if its root-3 obstruction survives one more repeat.
Write the query as (c,v₁,v₂,v₃,v₄) and M=Σ z v_z. Each row below gives
a necessary **and sufficient** tall equation on the entire five-coordinate
space. Each compatible query has exactly one split, in order E₂,E₃,O₂,O₃.

| state | extra (1,1) digits | tall equation | split for (3,3400) | split for (4,3440) |
|---|---:|---|---|---|
| P | 0 | c−M=0 | none | none |
| P | 1 | c+M=0 | none | none |
| S | 0 | c+2M=0 | 3042 | 0421 |
| S | 1 | v₁+3v₂+2v₃+4v₄=0 | 2423 | none |

The same two rejections on P conceal a sign change. On S the new
equation loses the forcing coordinate entirely and uses a moment functional
independent of M. In particular, even allowing the coefficients to vary,
tracking c and M alone cannot decide tall solubility after this repeat:
at c=0, outputs 0000 and 3100 both have M=0, but only 0000 passes.
The wide equation still matters for acceptance.

Derivation: at (s,k) use the relation at shift s+1, k+1 rows and k columns.
Restrict its input to u₁=0, set c=u₄, take O from its output, and solve
u_z=−3zˢE_z for z=2,3. Adjoin free E₁,E₄ and project by
v_z=E_(z²)+z O_(z²). The resulting graph has four pivots in the five
query coordinates at all four endpoints; its projected annihilator gives
the displayed equation. A second implementation enumerates every tall
basis combination and both free coordinates and checks the whole graph.
Both use the same recursively computed rectangles; no dense original
matrix replay at these enormous shifts is claimed.

Reproduce with `python3 -m search.tall_axis_response` (0.16 s) and the
previous joint regression `python3 -m search.odd_axis_collision` (0.28 s).
Python standard library, deterministic, only the two exact prefixes of
3 December and their (s,k)→(2s,2k+1) successors. No Lean change or
dependency on Challenge.lean. The latest in-tree weekly handoff located
was [21 November](results/2026-11-22-split-lines.md), with the detailed
13 November checkpoint. Rechecked [Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1)
on 4 December Sydney: their lower bound covers every odd-characteristic
ground field and irreducible P. This finite obstruction concerns attainment
for their named series. Uniform Δₚ=2N, the separate r=1 comparison and
the characteristic-two frontier receive no new conclusion here.

## Thursday, 3 December 2026 (Sydney)

**Auxiliary mathematical progress.** At the 30 November marginal collision,
which original rectangles decide the two final root-3 queries?
For an odd shift 2s+1 and forcing c at root j, Lean's
`relation_odd_axis_iff` pulls the query back to two rectangular relations
at s+1. The transported forcings before feedback are c and zⱼc at σj.
For requested output v the even and odd moments E,O satisfy
2E(σq)=v(q)+v(−q) and 2z(q)O(σq)=v(q)−v(−q), indexing −q by
its negated root. These equations and the two coupled memberships suffice.
The proof uses dyadic stream identities, injective root coordinates closed
under negation and squaring, and invertibility of 2. It requires no
nonsingular Hankel block. It extends the zero-input target test to the
axis and output coset query needed inside the next repeat.

Exact F₅ pullback from the final second square (2s+1,2k+1) to the
collision at (s,k), with the paths of 2 December. Both original states
were tested against both recorded queries. Enumerate all 625 choices of
(E₂,E₃,O₂,O₃), with the two square coordinates of each vector forced.
Entries count allowed splits on the tall and wide rectangles respectively.

| State | Input at root 3 | Output (1,2,3,4) | Tall | Wide | Common split |
|---|---:|---|---:|---:|---|
| P | 3 | 3400 | 0 | 5 | none |
| P | 4 | 3440 | 0 | 5 | none |
| S | 3 | 3400 | 1 | 5 | none |
| S | 4 | 3440 | 1 | 5 | (0,4,2,1) |

Thus tall-child solubility separates the states at *identical* queried
boundary data. It does not suffice for acceptance even on S. Both queries
on each state use its own correlated pair of rectangles. A general
criterion for the tall rejection or for compatibility remains open.

Reproduce with `python3 -m search.odd_axis_collision` (0.37 s, Python
standard library, no randomness). Each joint decision was checked against
membership in the recursively constructed square. The same recurrence
underlies that check. Replayed `python3 -m search.repeat_pullback` for
the endpoint queries. Guarded pinned Lean 4.35.0
`lake build FunctionFieldLittlewood.MergeResidual` passed (module 3.1 s).
A fresh import and `#print axioms` listed propext, Classical.choice,
Quot.sound. The table is a finite computation outside Lean.

Latest weekly handoff located in-tree: [21 November](results/2026-11-22-split-lines.md),
with the [13 November detailed review](results/2026-11-06-literature-review.md#13-november-2026-checkpoint).
Rechecked [Lai–Sprang v1, Theorem 1.2 and Remark 1.3](https://arxiv.org/html/2606.00633v1)
on 3 December Sydney. Their lower bound applies to every irreducible P
over every odd-characteristic field. The r=1 series agrees with
Adiceam–Badziahin. This pullback concerns sharpness for the named series;
uniform Δₚ=2N and the characteristic-two construction frontier remain unresolved.

## Wednesday, 2 December 2026 (Sydney)

**Auxiliary mathematical progress, exact computation at five.** Does the
unique normalized split allowed by the first child suffice if we retain
only the primitive output coordinates of the second? No. At the first
repeat of the rejected-switch control, the forced input is nonzero, both
primitive outputs agree, and both nonprimitive outputs are wrong.
This rules out even checking the full primitive pair on this class of
unique-split states. The first child there is singular.

Here are the actual second-child queries at both repeats. P and S start
at the 30 November marginal collision on the projector and swap paths.
C starts at (126,8), repeats 50 times, then appends (1,0),(0,1).
Each following digit is (1,1). Strings give four coordinates in root
order (1,2,3,4). The response column is one representative at the given
input. Its coset modulo V gives all possible outputs.

| Path, repeat | First Hankel nullity | Input | Required | Response | Basis of V | Accept |
|---|---:|---|---|---|---|---|
| P, 1 | 0 | 0430 | 3420 | 0243 | empty | no |
| P, 2 | 0 | 0030 | 3400 | 3440 | empty | no |
| S, 1 | 0 | 0000 | 3340 | 0000 | empty | no |
| S, 2 | 0 | 0040 | 3440 | 0141 | 1103 | yes |
| C, 1 | 1 | 0330 | 3020 | 0023 | empty | no |
| C, 2 | 0 | 0120 | 3420 | 4202 | empty | no |

At the final collision repeat both inputs lie on the root-3 axis. P
misses only root 3. S has the correct root-3 value in every output and
the full defect is 3(1,1,0,3), an allowed vertical correction. Thus an
invertible second-child requirement would discard the accepting path.

Method: at parent shift 2s enumerate all 25² pairs of half moments v,y
of shape (3,a,b,0). Exactly one pair satisfies first-child membership
(force(y),v) at each row, with force diagonal entries −3zˢ on primitive
roots and zero elsewhere. Query (force(v),y) on the second relation by
input pivot elimination and vertical membership. First Hankel nullity
equals the vertical dimension because evaluation injects on its kernel
([19 October, Lemma 1](results/2026-10-19-boundary-relation.md)).
This justifies using the 1 December unit chart on P and S; enumeration
retains the full relation on C.

Replay: `python3 -m search.repeat_pullback` (0.30 s, standard-library
Python, exact F₅, no randomness). The independent exterior endpoints
were rechecked by `python3 -m search.square_marginals` and
`python3 -m search.separating_suffix`. No uniform transition or proof of
Δₚ=2N follows. The r=1 comparison remains Adiceam–Badziahin.
The latest in-tree weekly handoff located remains [21 November](results/2026-11-22-split-lines.md).
On 2 December we verified [Lai–Sprang v1, Theorem 1.2 and Proposition 2.3](https://arxiv.org/html/2606.00633v1).
The former covers all odd-characteristic ground fields and irreducible P;
the latter excludes a divisible polynomial with a strict fractional-part
improvement at a nonnegative shift for their prime-field series.

## Tuesday, 1 December 2026 (Sydney)

**Auxiliary mathematical progress (Lean).** Can one eliminate a split at
an actual even-start terminal merge while retaining a singular second child?
Yes, whenever the first square Hankel matrix is invertible.
`relation_even_target_one_split_iff` applies at every shift 2s and size k
under the dyadic stream and root hypotheses of the even recurrence.
For a primitive split y, force the first child with −diag(w zˢ)(α+y).
Its unique moment response v is Eᵀ H⁻¹ E applied to that input, with
H at shift s and size ⌈k/2⌉. Test that v agrees with α on square
coordinates. The only remaining membership test asks the actual child
at s+1 of size ⌊k/2⌋ for output α+y at input −diag(w zˢ)v.
Existence of such a y is equivalent to parent acceptance. The second
child may have multiple outputs at that input.

This derives the input/output pair to query on one side of a digit.
The determinant hypothesis is on H itself. A full boundary graph alone
does not supply this hypothesis. Persistence of this chart and a uniform
accepting path remain open. No prime search or randomized inputs.
Prepared Lean 4.35.0, guarded `lake build FunctionFieldLittlewood.MergeResidual`
(module 2.2 s). Import and `#print axioms` for both new lemmas gave only
propext, Classical.choice and Quot.sound.

Latest in-tree weekly handoff found: [21 November](results/2026-11-22-split-lines.md).
Rechecked [Lai–Sprang v1, Theorem 1.2 and Remark 1.3](https://arxiv.org/html/2606.00633v1)
on 1 December. Their positive lower bound holds for arbitrary odd-characteristic
fields and irreducible P. The r=1 stream is the Adiceam–Badziahin comparison.
Today's equivalence concerns sharpness for this series.

## Monday, 30 November 2026 (Sydney)

**Auxiliary mathematical progress.** The four square relations of a
correlated state cannot each be compressed to their input domain and
zero-input moment space while preserving deterministic terminal decisions,
even with the phase, capped size, and both indices modulo eight retained.

Over F₅ start at the projector and swap endpoints of 28 and 29 November,
respectively, and append (0,1) to each. Both then have (t,k) ≡ (7,7)
modulo eight and k ≥ 4. For R = R(t+d,k+i,k+i), let D be its input
projection and V = {v : (0,v) lies in R}. In root order (1,2,3,4)
the exact common data for (d,i)=(0,0) are D={u : u₄=−u₁} and
V=span(1,0,0,1). For the other three choices in {0,1}² the data are
D=F₅⁴ and V=0. Yet appending (1,1) twice rejects on the projector
path and accepts on the swap path. Equal summaries would give identical
answers on this common continuation under any deterministic transition
and readout. This disproves their sufficiency.

A relation also determines a map D → F₅⁴/V. At (0,0) the class of
the output for input (0,1,0,0) has representatives (0,1,0,1) and
(0,0,0,3) on the two paths. Their difference lies outside V. This
identifies discarded information without proving that this single class
is sufficient. It leaves open transport with further primitive split data.

Replay with `python3 -m search.square_marginals` (4.1 s, standard-library
Python, exact arithmetic, no random seed). Boundary recursion compares
all four square pairs. Independent exterior recursion checks both final
decisions with integral seeds through indices 144 and 80 inclusive.
Discovery checked all four digits and all length-two and length-three
continuations of the projector, swap and supplied unipotent endpoints.
Their accepting continuations through length two agreed. Length three
separated the controls and led to the intermediate collision above.
This is an ordinary computer-assisted exclusion at five. It supplies
neither a uniform attainment proof nor a new characteristic-two construction.

The latest weekly handoff available in this checkout is the [21 November
summary](results/2026-11-22-split-lines.md). A 28 November review was
unavailable here. Rechecked [Lai–Sprang v1, Theorem 1.2 and Remark
1.3](https://arxiv.org/html/2606.00633v1) on 30 November Sydney. The
lower product bound covers arbitrary odd-characteristic fields and every
irreducible P. The r=1 stream coincides with the Adiceam–Badziahin
comparison. Today's exclusion concerns sharpness for the specified stream.

## Sunday, 29 November 2026 (Sydney)

**Auxiliary mathematical progress.** Acceptance after the separator suffix
((0,1),(1,1),(1,1)) does not force a primitive projector, even for actual
correlated graph children with both nonprimitive blocks invertible at five.
Start at (q,k)=(62,8), repeat (1,1) 68 times, append (0,0),(0,1), then
the separator suffix. With t=q+1 the endpoint is
(595018176841575296925668,85002596691653613846511).

In Saturday's root order the two primitive input rows of the right-hand
graph block are 4203,4022 for child zero and 4022,4203 for child one.
Both graphs have identity input block. Transpose and multiply by 3 as in
Saturday's phase-four calculation. The nonprimitive blocks have rows
(2,2),(4,1) and (2,2),(1,4), respectively, with determinants 4 and 1
modulo five. Both send (2,2) to (3,0). The primitive blocks are the
identity and the coordinate swap. Thus x=y=(2,2) satisfies all four
split equations. The primitive return fixes the diagonal and negates the
antidiagonal, so has determinant 4 and squares to the identity. This
refutes the local necessity hypothesis. It leaves Saturday's particular
projector intact.

Replay with `python3 -m search.swap_return`. The exact boundary recursion
checks both graph blocks and the parent target. An independent exterior
recursion checks terminal contraction from the integral seed through
index 80 inclusive (about 2 s). Discovery enumerated phase-four windows
t=4,12,…,1020 and k=7,15,…,255 (6.2 s), then two arbitrary prefix
digits before the separator on the 126 and 62 rays after 0–118
repetitions, stopping at the first counterexample (4.7 s). All arithmetic
used standard-library Python, with no random seed. Sunday's reruns of
`python3 -m search.repeated_ray_cycle` (5.3 s) and
`python3 -m search.separating_suffix` (2.4 s) reproduced the full-state
returns and switch/repeat separation. The week's two periodic rays reject
pure repetition at five, while a suffix distinguishes states. The Lean
split criteria apply given the child maps. Today's graph identification
is a computer-assisted ordinary calculation.

The latest handoff recorded in this checkout is the [21 November summary](results/2026-11-22-split-lines.md);
a 28 November weekly review was unavailable here. Rechecked
[Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1) on
29 November Sydney. It covers every irreducible P over every odd-characteristic
field. The question here is uniform sharpness for that series. The r=1
comparison and characteristic-two frontier remain separate. No binary
candidate or novelty claim was introduced.

## Saturday, 28 November 2026 (Sydney)

At the 27 November separator the primitive-root return on the accepting path
is a rank-one projector over F₅. Its image is the forced opposite split line.
On the switched path the return has no nonzero fixed vector. In particular
the accepting lift does not exchange equal primitive halves.

Use the exact two endpoints from `search.separating_suffix.endpoint(126, 50,
(d,(0,1),(1,1),(1,1)))`, with d repeated or switched. Both have phase 4.
In root order (1,2,3,4), both incoming relations have graph bases [I|G].
At parent input zero the parity merge feeds only primitive coordinates
(2,3), multiplying the opposite split by −z²/2 = 3. The parent target
at root 1 fixes each child's nonprimitive coordinates at (3,0), by adding
and subtracting the projection equations at opposite roots. Write x,y
for the two primitive halves. For child a let Cₐ,Tₐ be the nonprimitive
and primitive output blocks of 3Gᵀ restricted to primitive inputs.
The first child forces y via C₀y=(3,0), then x=T₀y. The remaining tests
are C₁x=(3,0) and T₁x=y. Lean proves this elimination for any field with
invertible C₀ in `primitive_graph_split_iff`. The identification of the
blocks with the recursion here is ordinary exact arithmetic.

For reproducibility, these are the two primitive input rows of each G,
obtained by `BoundaryRelations(5).recursive(t//2+a,(k+1-a)//2,(k+1-a)//2)`,
taking rows 1,2 and columns 4–7, zero-based, at the endpoints above.

| path | child 0 rows | child 1 rows | y | x | (C₁x,T₁x) |
|---|---|---|---|---|---|
| repeat | 2140, 4411 | 3124, 4224 | (3,0) | (4,1) | ((3,0),(3,0)) |
| switch | 2102, 4041 | 0130, 2311 | (4,2) | (2,4) | ((4,2),(2,0)) |

Thus T₁T₀ has rows (1,4),(0,0) after repetition and (4,3),(2,1)
after switching. On repetition both C blocks are invertible. Each child
therefore defines a single homogeneous lift line, and their shared
normalized lift proves equality of their annihilator row spaces.
On switching det(I−T₁T₀)=4. Neither comparison uses a search across primes.

Exact checks used standard-library Python, enumerating all 25 first-child
primitive inputs per endpoint (under one second, no seed), and the pinned
guarded Lean 4.35.0 build of FunctionFieldLittlewood.MergeResidual.
The latest available 21 November human literature handoff and binary
frontier are in the [22 November report](results/2026-11-22-split-lines.md).
[Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1), accessed 28 November
Sydney, proves failure for every irreducible P in odd characteristic.
This auxiliary result leaves uniform sharpness, the r=1 comparison and
the characteristic-two frontier unchanged.

## Friday, 27 November 2026 (Sydney)

**Auxiliary mathematical progress toward sharpness.** The switched and
repeated successors can have different terminal languages at five. Start at
(q,k)=(126,8), take n=50+15m repeated (1,1) digits, m≥0, then choose
(1,0) or (1,1). The common suffix ((0,1),(1,1),(1,1)) rejects after the
switch and accepts after repetition. This length is minimal across comparisons
at all recurrent positions on both studied rays.

At m=0, in the five columns (h,w), both final restricted matrices after
repetition have reduced row basis [I₄ | c] with c=(1,3,4,0)ᵀ. The unique
normalized lift is (1,3,4,0,4). After switching, the two last columns
are (2,4,3,4)ᵀ and (0,2,1,4)ᵀ. The right child alone forces h=0,
and the stacked kernel is zero. The [full-state return](results/2026-11-23-ray-cycles.md)
at 48 and 63 transports the calculation to every m: for an arbitrary
digit (u,v) and output component (d,i,j), its child at row parity a has
index (⌊(u+d+a)/2⌋,⌊(v+i+1−a)/2⌋,⌊(v+j+1−b)/2⌋), where b is the
parity of 2q+u+1+d+a. Thus both the child indices and merge phase are
determined by the digit, component and stored phase. Equality propagates
under the entire suffix.

Run `python3 -m search.separating_suffix` (2.31 s, standard-library
Python, no random seed). Exact root-coordinate elimination exhausts lengths
0,1,2 over all four digits at indices 103–117 on seed 62 and 48–62 on
seed 126. For the separator it also checks the restricted child kernels.
A separate exterior calculation starts with integral coefficients through
144 inclusive, reduces each nonzero form projectively modulo five, and
checks the final target contraction on both paths. The large final windows
are handled by parity recursion. This is a computer-assisted ordinary
proof about these suffixes. Uniform Δₚ=2N remains unresolved, and the
r=1 comparison is separate.

The latest available weekly handoff is the 21 November review summarized
in the [22 November report](results/2026-11-22-split-lines.md). Rechecked
27 November Sydney: [Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1)
proves the lower product bound for every odd-characteristic field and every
irreducible P. This experiment addresses sharpness for their stream.
No characteristic-two candidate was investigated.

## Thursday, 26 November 2026 (Sydney)

**Verification progress toward odd-prime sharpness.** Can singular children
be tested for a common split without certifying their kernel dimensions?
In the restricted equations of `search/cycle_exit.py`, take the first
column of each child as c or d and the remaining four as A or B. At h=1
the conditions are c + Aw = 0 and d + Bw = 0 for the same w. The new
`shared_split_iff_stacked_column_span` proves these hold for some w exactly
when the stacked first column lies in the span of the paired split columns.
The coefficients of that linear combination are −w. Stacking preserves the
correlation even when either child has several admissible splits.

The theorem takes the restricted matrices as input. Identifying them with
the boundary relations of a particular digit path is a separate obligation.
No numerical search or new suffix exclusion was used. The r=1 comparison
remains separate. The 21 November literature handoff and binary frontier
are recorded in the [22 November report](results/2026-11-22-split-lines.md).
Rechecked 26 November that the published lower bound covers every irreducible
P over every odd-characteristic field. [Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1).

With the prepared pinned Lean 4.35.0 environment, guarded
`lake build FunctionFieldLittlewood.MergeResidual` took 5.19 s.
An independent import and `#print axioms` reported only propext,
Classical.choice and Quot.sound.

## Wednesday, 25 November 2026 (Sydney)

**Auxiliary mathematical progress.** Over F₅ neither seed (62,8) nor
(126,8) can accept immediately after any number of (1,1) digits followed
by any one digit. For (0,0) this follows by even-shift stripping and the
previous ray exclusion. For (0,1) it follows by even-shift odd-size
rejection. For (1,1) it is the [previous exclusion](results/2026-11-23-ray-cycles.md).
The new case (1,0) has zero common homogeneous split at every prefix.

Indeed, at prefix (q,k) the switched first square has raw start t=2q+2
and size 2k. Its square children have raw starts q+1 and q+2 and size k.
For each actual child, transform its root boundary plane to residue coordinates
by evaluating the forcing polynomial on indices modulo four and applying
the inverse finite Fourier transform to the output moments. Pull its
annihilator equations back along the parity map at the parent boundary
(f,s)=(0,h·1). The five unknowns are h and the four shared split entries.
Stacking the two restricted matrices gives rank five throughout.
Normalizing to h=1 would give four times the unit root target, an equivalent
membership test over F₅. Independently the integral exterior recurrence,
reduced projectively modulo five, gives nonzero target contraction after
merging components 0 and 4 at phase t mod 8.

The verified full-state returns at indices 118→103 and 63→48 identify
all later switches with tested positions: the switch uses only two state
components and the phase. The check exhausts n=0,…,117 and 0,…,62
respectively. Among the 15 recurrent phases per seed, both children meet
h=1 individually at 8 and 7 positions, respectively, yet their affine
slices are disjoint. At 2 and 1 positions respectively a child kernel is a
plane, so assuming both cofactors define lines would omit genuine cases.

Reproduction from the repository root with Python 3.12.14, standard library,
no random seed: `python3 -m search.repeated_ray_cycle` (5.79 s), then
`python3 -m search.cycle_exit` (5.84 s). The integral seed endpoints
are 80 and 144 inclusive. This is a computer-assisted ordinary exclusion.
It leaves paths continuing after the switch, other seeds and other primes
undecided. The separate r=1 comparison remains. No characteristic-two
candidate or Lean claim was used.

The latest weekly handoff available in-tree is summarized in the
[22 November report](results/2026-11-22-split-lines.md), with the detailed
13 November checkpoint linked there. Rechecked 25 November Sydney:
for every odd-characteristic field and every irreducible P, Lai–Sprang
prove a positive lower bound. Our question concerns its sharpness.
[Lai–Sprang v1, Theorem 1.2](https://arxiv.org/html/2606.00633v1).

## Tuesday, 24 November 2026 (Sydney)

**Verification progress toward the auxiliary odd-prime target.** For two
certified homogeneous child lines, the shared-split residual vanishes at
the target exactly when both first coordinates are nonzero and
d₀ • v₁ = d₁ • v₀. A zero first coordinate excludes the affine slice even
when the cross-products agree. The proof constructs the common split
d₀⁻¹ • v₀ in the accepting case. The child-span identifications are explicit
hypotheses. A zero cofactor vector by itself supplies no such identification.

The prepared Lean 4.35.0 guarded build `lake build FunctionFieldLittlewood.MergeResidual`
took 5.16 s. Importing the module and running `#print axioms` on
`mem_line_slice_iff` and `two_merge_line_slice_iff` reported only
propext, Classical.choice and Quot.sound. The proof is field-general.
It supplies no switched-digit witness, uniform attainment proof or binary
construction. The separate r=1 comparison stands.

The 21 November weekly review is available here through the coordinator's
handoff recorded on 22 November. The latest detailed in-tree checkpoint is
13 November. Rechecked 24 November that Lai–Sprang's published abstract
covers every irreducible P over every odd-characteristic field.
[Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1).

## Monday, 23 November 2026 (Sydney)

**Auxiliary mathematical progress.** At p=5 both prescribed repeated-digit rays
reject at all lengths. Their full boundary states enter 15-cycles after 103
and 48 steps. The full-minor ideal alone has no autonomous update even on
the first ray. Ordered nonzero line-pair transport remains unresolved.
[Proof, independent checks and next experiment](results/2026-11-23-ray-cycles.md).

## Sunday, 22 November 2026 (Sydney)

**Auxiliary mathematical progress.** At length four both actual N=4 rays
reject at every admissible prime. At least one ray always rejects through
incompatible unique outer splits. At p=53 the other ray has two children
that individually reject. This rules out a persistent invertible chart on
both rays and a length-four selector. The week also retired the unweighted
odd-dilation binary construction. Neither overall target is resolved.
[Proof, checks and next obligation](results/2026-11-22-split-lines.md).

## Saturday, 21 November 2026 (Sydney)

**Verification progress on the auxiliary odd-characteristic target.** Asked
whether one can transport the split compatibility test through another merge
when a child's internal restriction is singular. In
`TargetPreimage.two_merge_residual_iff`, Lean now proves a basis-free test
including inconsistent child equations. Write the two child systems as
`Uᵢ xᵢ = Aᵢ z − Bᵢ w`, with private inner splits xᵢ and shared outer split w.
First reduce Aᵢ and Bᵢ modulo im Uᵢ. In the product of these quotients,
reduce the paired A applied to z modulo the image of the paired B. The
result vanishes exactly when the original three splits exist. Using the
paired image retains the requirement that both children use the same w.
Unlike the October affine-slice criterion, no particular solutions are
inputs. The theorem applies to a target z=τ without invertibility or rank
hypotheses. It gives no value for the class on an actual ray.

In the residue-coordinate recurrence (`search/fraction_free_block.py`,
`maps` and `step`), apply the first-square merge to the next state:
its children are components 3 and 4, whose own child pairs are (3,7)
and (6,5) in the previous state. For each pair, stack the pulled-back
boundary equations and take Uᵢ to be their inner-split block. Compose the
remaining boundary block with the corresponding outer child map, taking
Aᵢ as its negative z-block and Bᵢ as its w-block. This identifies the
inputs by ordinary block algebra. The Lean theorem concerns linear maps;
the residue-coordinate specialization and any prime-dependent evaluation
remain outside its proof. Friday's two determinants for component 0 alone
do not supply the four grandchild equations.

Read the [13 November weekly checkpoint](results/2026-11-06-literature-review.md#13-november-2026-checkpoint)
with its stated coverage limits. Rechecked [Lai–Sprang v1, Theorem 1.2
and Proposition 2.3](https://arxiv.org/html/2606.00633v1) on 21 November
Sydney. Their bound covers arbitrary irreducible P in odd characteristic.
Sharpness remains a separate question, including the existing r=1 comparison.

Prepared Lean/mathlib pins unchanged. Guarded `lake build
FunctionFieldLittlewood.MergeResidual` and `lake build FunctionFieldLittlewood`
each took 4.2 s. The pinned `lake env lean` audit (3.1 s) printed only
propext, Classical.choice and Quot.sound for both new lemmas. Universal
linear algebra, with no finite search, seed or use of Challenge.lean.

## Friday, 20 November 2026 (Sydney)

The [paired-covector calculation](results/2026-11-20-paired-covectors.md)
proves that neither child alone supplies a descending covector on at least one
actual ray at the first autonomous merge for each N=4 admissible prime.
Independent exact window determinants give product gcd 32. Coupled lift
equality at tau remains unresolved under iteration. Auxiliary mathematical
progress only.


## 2026-11-19 (Thursday, Australia/Sydney): odd-dilation obstruction in Lean

- **Classification: VERIFICATION/INFRASTRUCTURE PROGRESS.** Asked before
  implementation whether yesterday's infinite support stream has the stated
  all-scale cancellation and exact first index. Lean now proves it for
  ell>2, N>1, ell|N, hence all intended odd-prime powers. Actual nonzero
  polynomials have product 2^(-(ell-2)N ell^a) below every dyadic threshold.
  Root-sum identification, transcendence and extension transport remain
  ordinary. No new characteristic-two construction, odd sharpness or novelty.
- Read 13 November weekly review, current roadmap, 15–18 November records and
  actual certificate/Laurent/product sources; targeted Lai–Sprang v1, ANL v2
  §7.2 and Garrett–Robertson v2 §5 rechecked 18 November UTC / 19 November
  Sydney. Weekly journal-access gaps retained; no broad daily review.
- Default pinned build, standard-axiom audit and unchanged independent
  rational/root readback pass. Inclusive endpoints, wrong first indices,
  ell=2 boundary and odd-characteristic r=1 retained. No new finite box,
  Python algorithm or full Python-suite claim. Challenge.lean:37 and assumed
  downstream claims unused. Source proof snapshot:
  9051cef8f180b2581277379ad395356b5d0c0841.
- Saved START and recovery read; complete prepared gate passed twice, before
  work and after refresh, without install/download, pin or runtime changes.
  Expected clean origin/work at 7ef2b54 verified; fetch and ancestry safe,
  work preserved, main created and FF-only current. No applicable AGENTS or
  competing local writer found. Development proof/audit errors corrected.
- [Scope, source versions, commands, timings and limitations](results/2026-11-19-odd-dilation-lean.md).
  Next substantive step needs a replacement seed escaping this cancellation
  before searching, or compatible covectors on the actual odd-prime rays.
  More formalisation of this retired family is unnecessary. Coordinator owns
  Raksasa sync and its paused local schedule; neither was changed here.

## 2026-11-18 (Wednesday, Australia/Sydney): odd-dilation construction obstruction

- **Classification: MATHEMATICAL PROGRESS on a failed characteristic-two
  construction family.** An ordinary theorem rules out the direct unweighted
  odd-prime dilation analogue of Lai–Sprang for every odd prime ell and
  N=ell^r, r>=1. At L=ell^a, R=1+t^(NL), shift L has exact first index
  (ell-1)NL, giving unbounded defect (ell-2)NL. No characteristic-two
  conjecture resolution, uniform odd sharpness, Lean theorem or novelty claim.
- Before code, asked whether primitive cube roots in F_4 preserve the key
  binomial-multiple nonvanishing property. The bounded pilot stopped at
  d=3,m=1,R=1+t^3,j=6, after shifts 0,1 only. A seven-scale ternary check
  informed the proof; no completed degree/shift box or finite optimum claimed.
  The root sum descends to F_2 with support determined by ell-free unit part
  modulo ell*N. Off-lattice coefficients cancel after dilation; lattice rows
  reproduce the base first-index pattern. This proves the all-scale result.
- Read the 13 November weekly review and 15–17 November/current actual sources.
  Targeted Lai–Sprang v1, ANL v2 §7.2/Theorem 2.2, Garrett–Robertson v2 §5
  and Christol et al. (1980) Theorem 1/§8 checked. The new streams are
  nonperiodic and ell-automatic; Christol/Cobham imply transcendence over
  F_2(t). Thus the rational/quadratic and listed unbounded-window examples
  did not already supply this retirement. Bounded source coverage and weekly
  journal gaps retained; no broad review, source-absence or priority claim.
- Independent F_2 rational long division of the logarithmic-derivative seed
  checks five fixed (ell,r) contexts at a=0,...,3, inclusive endpoint 17150.
  Direct primitive-root sums in four checked small binary fields verify
  normalization, endpoint <=2450. Focused tests disable the unit-part formula,
  reject wrong indices/terms/shifts and retain p=3/r=1 comparison. Exact
  standard-library arithmetic, no random seed. All retained checks pass;
  no Lean source/build/audit. Challenge.lean:37 supplies no premise.
- Complete saved readiness check passed without runtime installation/download;
  expected origin and clean a8b0762 verified, fetched main, ancestry checked,
  work preserved, main created and FF-only current. Bootstrap recovery read.
  Saved Start was unavailable in mounted/local/cloud skill locations; explicit
  standing instructions followed. No applicable AGENTS found. One scratch
  relative-module invocation failed before computation and was corrected.
- Retire this precise family across all ell, r and splitting fields. Weighted
  and different-numerator variants remain outside scope and need a motivated
  escape from the cancellation mechanism before any search. Neither main
  target is settled. Full theorem, sources, commands, timings and limits:
  results/2026-11-18-odd-dilation-obstruction.md and companion validation.
  Parent handles Raksasa sync and paused schedule; no other checkout, runtime,
  dependency, security, schedule or environment-publication change here.

## 2026-11-17 (Tuesday, Australia/Sydney): moving-dual attempt did not close

- **Classification: NO USEFUL INCREMENT.** No new Lean theorem, accepting
  length, all-length obstruction, prime decision or characteristic-two result.
  No viable new formal lemma on the substantive proof path was obtained;
  routine duality formalisation was deliberately not substituted for it.
- Read the 13 November weekly human-literature checkpoint, current roadmap,
  15–16 November results and actual BoundaryRelation, CorrelatedState,
  TargetPreimage, TerminalDetection and fraction-free sources. Saved Start and
  bootstrap recovery read; complete shared readiness gate passed, no downloads.
  Clean generated `work` at f2f6a60 matched the expected fetched solresol
  origin/main. Verified ancestry, preserved work, created tracking main and
  checked FF-only current. Sydney date is Tuesday 17 November (16 November UTC).
- Question before implementation: can Hankel symmetry supply a specific moving
  rejection covector whose target pairing remains nonzero under parity merge?
  Such a rule with controlled nonvanishing would justify a Lean lemma for the
  remaining repeated-block mechanism; a rule requiring the original full
  compatibility problem would not. No fixed-envelope search was repeated.

Here is the precise attempted rule, in the existing **normalized root**
coordinates (not the integer Fourier/residue chart). Put `D_a=transport z σ a`
and `K_s=diag(w_z z^s/H)`, where `w` selects the primitive roots and `H=N/2`.
In particular `K_s(1,1)=0`, including N=2. An even-start merge sends

    (u,v0,v1) -> (D0 u-K_s v1,v0), (D1 u-K_s v0,v1),
    v=D0^T v0+D1^T v1.

Let `(a0,b0)` and `(a1,b1)` annihilate the respective child relations, using
the ordinary dot product. They induce the parent annihilator
`(D0^T a0+D1^T a1,b)` **provided both vector equations hold**:

    b0-K_s a1=D0 b,       b1-K_s a0=D1 b.                (*)

This follows by adding the two child annihilator evaluations and substituting
`v`; K_s is diagonal. At root 1 the squaring fibre is {1,-1}, so (*) gives
`b(1)=(b0(1)+b1(1))/2`. This is the exact pairing with the terminal target
`(0,e_1)`. For an odd start the conditions instead are
`b1-K_s a0=D0 b` and `b0-K_(s+1) a1=D1 b`; the pairing formula is unchanged.
These are ordinary algebraic identities, **not kernel-checked results**.

The difficulty is existence of a pair satisfying (*) with nonzero pairing.
For square children, Hankel symmetry gives covectors `(-v,u)` from relation
vectors `(u,v)`: `-v·u'+u·v'=0` follows by transposing the symmetric Hankel
matrix. This does not remove (*). Its primitive-root coordinates, where every
`D_a b` is zero, still impose coupled constraints on the two choices.

A bounded check used only the **pre-existing semantic controls**, rather than
new words, lengths or primes. Over F_5, the accepted parent `(q,k)=(311,12)`
has two rejecting children `(t,m,n)=(156,6,6),(157,6,6)` (raw t, not q).
The rejected control `(313,12)` has rejecting children `(157,6,6),(158,6,6)`.
Their root order is `(1,2,3,4)`. The following exact relation vectors have
`u=e_1`; their covectors `(-v,u)` all pair with the target as **1**:

| p | raw t | size | polynomial vector x | moments v |
| --- | --- | --- | --- | --- |
| 5 | 156 | 6 | 0,4,2,0,3,3 | 2,0,2,3 |
| 5 | 157 | 6 | 4,2,0,3,3,0 | 2,0,4,2 |
| 5 | 158 | 6 | 2,2,1,2,0,0 | 2,1,1,4 |
| 5 | 314 | 12 | 0,2,2,0,3,2,3,1,0,4,3,0 | 0,4,1,2 |
| 3 | 1 or 2 | 1 | 1 | 1,1 |

For the accepted F_5 parent, the first two chosen covectors give primitive-root
coordinates `(0,2)` and `(0,1)` on the two left sides of (*), respectively;
thus neither can equal `D_a b`, despite their nonzero average target pairing.
The accepted parent polynomial is the existing `sharp5Terminal` vector
`2,3,4,0,1,3,3,3,1,3,2,1`, whose root evaluations are `e_1`.
The r=1 accepted control `(p,q,k)=(3,1,2)` has polynomial vector `(2,2)`
and two rejecting size-one children at raw t=1,2. Thus even simultaneous
child rejection does not suffice; this is a diagnostic of the proposed rule,
not a new general obstruction or theorem about either research ray.

Discovery used existing `BoundaryRelations.direct`, `null` and `_Affine`;
each displayed vector was then read back by direct modular sums from the
independent `oracle('lai_sprang',p,j)/H`. Specifically checked `A_t x=E u`
and `E^T x=v`, and for the two accepted parents `A_t x=0`, `E^T x=e_1`.
All sums use inclusive coefficient endpoints at most **336**; exact arithmetic,
standard-library Python 3.12.14, no random seed. Inline commands and successful
outputs are retained in the task transcript. No new search infrastructure,
Python module/test, Lean source, dependency or pin changed; no build or axiom
audit is claimed. Challenge.lean:37 supplied no premise.

Targeted primary recheck, accessed 16 November UTC / 17 November Sydney:
[Lai–Sprang](https://arxiv.org/abs/2606.00633), sole displayed v1, 30 May 2026;
[Theorem 1.2 and reduction](https://arxiv.org/html/2606.00633v1) prove the known
odd-characteristic lower bound, not uniform attainment. Weekly coverage and
journal access limits remain. A screened F_2 fallback with `a(2n)=a(n)`
and periodic `a(2n+1)` would satisfy `Y+Y²=x B(x²)`, where
`B(x)=sum a(2n+1)x^n` is rational. This is already covered by the
rational/quadratic exclusion; rechecked
[Adiceam–Nesharim–Lunnon v2, §7.2](https://arxiv.org/html/1806.04478v2#S7.SS2)
(11 October 2020), which attributes the quadratic theorem to de Mathan–Teulié.
The 2004 proof was not separately audited. No binary candidate or
extension-field exclusion was inferred. No broad literature review was repeated.

Next useful step: a concrete choice of compatible child covectors solving (*)
on the actual repeated rays, with a proved nonzero target pairing, or a
different motivated reachable family. Merely maintaining a child rejection
flag or formalising the displayed dual pullback does not solve that obligation.
No such choice was found in this bounded attempt; uniform sharpness and the
characteristic-two frontier remain unchanged. Parent owns Raksasa sync and
keeps the local schedule paused; this worker took neither action.

## 2026-11-16 (Monday, Australia/Sydney): fixed common linear-envelope obstruction

- Read the 13 November weekly human-literature checkpoint, saved Start, bootstrap
  recovery, current roadmap/log and actual recurrence/target sources. Complete
  saved readiness gate passed before work and after fetch without downloads.
  Clean generated work at 0e38db2 matched expected fetched solresol main;
  ancestry checked, work preserved, tracking main created and FF-only current.
- Before coding, asked whether a fixed per-component linear envelope preserved
  by phase-3 `(1,1)` could exclude the terminal target for both actual N=4 rays.
  Exploratory rational closure saturates. Two integer transverse-pair
  determinants have gcd 18, proving that every admissible prime has a pair
  spanning the whole first-square boundary space. Thus no proper fixed common
  first-square envelope can contain both rays from m=2, even when chosen for p.
- Classification: MATHEMATICAL PROGRESS on a precise auxiliary failed invariant.
  Neither substantive target changes. No accepting length, all-length rejection,
  new prime decision, characteristic-two result, Lean theorem or priority claim.
  Coupled/nonlinear constraints, moving covectors, one-ray choices and later
  tails are not excluded. Transversality does not test terminal acceptance.
- Reused existing integral seeds and m=0,1,2 propagation, with one first-square
  image of the fixed map to test the invariant. Independent full original-window
  114-by-114 Fraction determinants and an integer Bezout identity verify both
  values, through coefficient 1156 inclusive. No target query at m=3, length
  sweep, suffix/prime/graph search or normalized specialization. Relevant tests
  disable generator calls during readback, reject four certificate corruptions
  and retain accepted/rejected and r=1 controls. Prepared guards; stdlib code,
  exact arithmetic, deterministic. Initial dimension assertion corrected from
  112 to 114, failed output retained; all final checks pass. No Lean source
  changed and no new build/audit claimed; Challenge.lean:37 unused.
- Proof, exact inputs, commands/times/pins/hashes and limits:
  results/2026-11-16-linear-invariant-obstruction.md and linked evidence.
  Targeted Lai–Sprang v1 theorem/equation/reduction accessed 15 November UTC /
  16 November Sydney; weekly source limits remain. No broad daily search,
  dependency/runtime/security/schedule/environment-publication or other checkout
  change. Parent handles Raksasa reconciliation after verified push.
- Next requires a specific moving-covector rule with controlled target pairing
  or nonlinear full-tuple identity; otherwise change the reachable family.
  Do not expand repetition lengths or formalize this obstruction as a substitute.

## 2026-11-15 (Sunday, Australia/Sydney): fraction-free compatibility integration

- Read 13 November weekly checkpoint on clean fetched main 19bc3a6; saved
  runtime gate passed before work and after refresh, no installs/downloads.
  Expected solresol origin, ancestry and clean work verified; preserved work,
  created tracking main. Read saved Start and bootstrap recovery instructions.
- Question stated before coding: propagate `(1,1)^m` on the two actual N=4
  inputs without rational pivots while retaining full simultaneous compatibility.
  Integral residue maps and exterior contraction now give the exact all-length
  recurrence and complete 56-coordinate target test. Nonvanishing at every
  admissible prime follows from actual dimension and no-invisibility, not samples.
- Classification: VERIFICATION/INFRASTRUCTURE. No accepting length, preserved
  residual identity, all-length rejection, Lean theorem or main-target advance.
  Monday's selector obstruction changed the mechanism; neither weekly target
  changed. Handoff-only 13/14 November timeout histories remain inconclusive.
- Only old lengths 0,1,2: 96 original-root-sum whole-relation controls at p=5,13,
  inclusive endpoint 579; three existing accepted/rejected controls include r=1.
  Six residual gcds equal 1 without an all-length inference. No new search range.
  Dyadic regressions, selector readback and three existing Lean axiom audits
  passed under prepared guards; pins unchanged, no new build or full-suite claim.
- Exact law, ordinary proof, commands/timings and limits:
  results/2026-11-15-fraction-free-integration.md and linked validation records.
  Next derive a motivated full-residual invariant under the stabilized map,
  or change the reachable family. No further infrastructure packaging or lengths
  substitutes for that step. Raksasa sync remains a separate coordinator task.

## 2026-11-10 (Tuesday, Australia/Sydney): dyadic ray in Lean

- Scheduled 9 November 21:20 UTC, executed 9 November UTC / 10 November AEDT.
  Complete prepared gate passed including Scholz; saved shared START.md was
  available and read. No setup/download, runtime, pin or sibling changes. Clean
  generated work at dab78a6 matched fetched main; ancestry checked, work kept,
  tracking main created and FF-only current. No competing local research writer;
  coordinator handled account-level overlap. Reviewed current sources, TODO,
  8–9 November results and 6 November human-literature handoff.
- Question stated before coding: verify the actual infinite dyadic coefficient
  window and endpoint sign change uniformly, as input to a prime-dependent
  transport recurrence. DyadicRay proves raw interior copying, the signed
  endpoint, seven full relation equalities, full stored-state stabilization
  including phase/size, at most two ray states and shared continuation equality.
  Canonical p=5 specialization covers every a>=6, with stable tail a>=7.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on the 8 November
  ordinary argument. No new sharpness mathematics, accepting word, transport
  recurrence, new prime, characteristic-two result or novelty claim. Distinct
  corner relations and the pencil remain ordinary, not newly Lean-proved.
- Default build passed; 15 declarations and four kernel controls use standard
  axioms only. Existing Challenge.lean:37 is outside audited closures. Original
  root-sum dyadic regressions pass, through index 1056; no algorithm or search
  change and no full Python-suite rerun. Exact pins/dependencies rechecked.
  Proof snapshot 1c937cfae402cc5e8fbfd4dac3e4b79600dac4f4; commands, bounds,
  diagnostics, available timings and hashes in the dated validation record.
- Targeted Lai–Sprang v1 source access 9 November UTC / 10 November Sydney;
  retain weekly coverage limits. No Raksasa or schedule action; coordinator
  owns safe sync with its local schedule paused. Remote CI not checked.
- Next derive the prime-dependent block recurrence and sufficient simultaneous
  target compatibility, or change the reachable family. Do not repeat this
  stabilization or substitute routine formalisation for the substantive question.
  Scope and proof: results/2026-11-10-dyadic-ray-lean.md.

## 2026-11-09 (Monday, Australia/Sydney): selector specialization obstruction

- Scheduled 8 November 21:20 UTC, executed 8 November UTC / 9 November AEDT.
  Complete prepared startup check passed including Scholz without setup or
  downloads. Expected origin, clean work and fetched main matched bb77f898;
  ancestry verified, work preserved, tracking main created, FF-only current.
  No competing local writer found; coordinator checked account-level overlap.
  Read current sources/roadmap, bootstrap recovery and 6 November weekly
  human-literature review. Saved Start was unavailable in cloud/executor
  catalogues and local skill locations; explicit standing instructions followed.
- Asked before coding whether the known five-digit selector extends uniformly
  across N=4 primes or has an exact integral specialization obstruction. Two
  integer terminal systems at q=2001,4049, k=284 have left annihilators with
  target pairings exactly 5 and 1. Direct retained primal establishes the first
  case in characteristic 5. Fourier residue sums connect these integer systems
  with actual terminal targets; previous stabilization extends to all a>=6.
  Thus W accepts T(2^a-2,8) iff p=5 and a=6, for every p=5 mod 8 and every
  extension of its prime field. This word cannot be the desired uniform selector.
- Classification: MATHEMATICAL PROGRESS on an auxiliary acceptance obstruction.
  No new prime decision, uniform Delta_p=2N, characteristic-two result, Lean
  theorem or novelty claim. Other words and prime-dependent continuations are
  not excluded. No new suffix/prime enumeration or attainment search occurred.
- Readback expands the integer generating series and checks exact annihilator
  and target identities without elimination, recurrence or SymPy. Original-root
  controls use p=5,13 through index4616 inclusive; prescribed state controls
  use p=5,13,29 and a=6,7,8. Ten corruptions, exact regeneration and the full
  Python suite pass; details/times/hashes in the dated validation record.
  No Lean source changed or new Lean build/axiom audit was claimed. Challenge's
  sorry and downstream assumptions supply no premise.
- Scratch failures: incorrect runpy invocation; two 60-second guarded large
  integer normalization/diagonalization timeouts; optional SymPy LLL assertion.
  None supplies mathematical evidence. Successful discovery uses preinstalled
  SymPy 1.14.0, opposite-order rational kernels, rank-four lattice normalization
  and elementary integer reduction. Final proof depends only on read-back
  integer identities, not those algorithms or their completeness.
- Targeted Lai-Sprang v1 recheck accessed 8 November UTC / 9 November Sydney;
  weekly coverage/journal gaps retained. Exact pins, dependencies, shared
  runtime/settings/security and sibling checkouts preserved. No Raksasa access
  or schedule change; coordinator owns separate safe sync with local schedule
  paused. Proof and scope: results/2026-11-09-selector-specialization.md.
- Next derive another or prime-dependent accepting criterion, or change the
  reachable shift/size family. Extending this exponent or replaying W cannot
  supply uniform acceptance. Stop after this coherent audited obstruction.

## 2026-11-08 (Sunday, Australia/Sydney): an exact reachable two-point family

- Complete saved-runtime readiness check passed, including the previously
  missing Scholz receipt. No repair or publication was performed here.
  Clean work at 8d9d788 matched the expected origin and fetched main; ancestry
  verified, work preserved and tracking main created. Read saved START,
  current sources/roadmap and 6 November weekly human-literature review.
- Asked before coding whether T(2^a-2,2N) sweeps the missing projective line.
  Derived the entire original coefficient window for every odd prime, including
  r=1. Seven full relations stay fixed for a>=2r+2. The remaining square is
  one pencil member at a=2r+2 and a distinct, stable member for all larger a.
  An endpoint-row functional proves the full algebraic pencil, while actual
  coefficients restrict this ray to exactly -1,+1. Increasing the exponent
  cannot provide a freely chosen accepting parameter.
- Classification: MATHEMATICAL PROGRESS on auxiliary reachable structure.
  No uniform acceptance, new prime decision, characteristic-two result, Lean
  theorem or novelty claim. The week's projective/conic/selector mathematics
  and bordered/short-window verification remain separate; neither target is
  settled. Next seek a criterion meeting one of these two reachable lines
  uniformly in p, or an obstruction requiring a different shift/size family.
- Exact independent original-root-sum controls cover p=3,5,13,41,
  s=r+1,r+2 and three stated exponents, through original index 1056 inclusive.
  Actual state/direct comparisons and the full abstract endpoint pencils pass.
  No attainment/suffix search, new tool, Lean change or assumed target was used.
  Commands, timings and full-suite result are in the dated validation record;
  ordinary proof and limits: results/2026-11-08-dyadic-corner-family.md.
- Targeted Lai-Sprang v1 recheck on 7 November UTC/8 November Sydney; retain
  weekly source/access limits. No broad daily search or binary revival. No
  setup/download, dependency/runtime/security/schedule/settings, sibling or
  user-host change. Parent owns any Raksasa synchronization after push.

## 2026-11-06 (Friday, Australia/Sydney): the missing corner affects acceptance

- Read saved START, recovery instructions, latest available 30 October weekly
  literature review, current roadmap, recent results and actual sources.
  Prepared env.sh/check.py passed before work and after refresh. Clean generated
  work at 0d989a3 matched expected origin and fetched main; ancestry checked,
  work preserved, tracking main created and FF-only current. Controller had
  already checked task/environment overlap; no overlapping process was found.
- Asked before coding whether the two transport laws can distinguish terminal
  outputs on the fixed T(62,8),T(126,8) pair. Shared suffix
  (1,1),(0,1),(0,1),(0,0),(1,0) gives T(2001,284) accepting and T(4049,284)
  rejecting. Seven-relation identification fails even for terminal decisions.
  The projective response is used twice by the next conic. Nine independent
  boundary ports retain the SAME line parameter; exact affine response and a
  two-minor polynomial Bezout identity select only [0:1], over every F_5
  extension. Actual parameters are 0 and 4; other completions need not be reachable.
- Classification: MATHEMATICAL PROGRESS on auxiliary acceptance structure,
  strengthening a previously open terminal-language obstruction. No uniform
  accepting family, new prime decision, characteristic-two result, Lean theorem,
  general minimality or priority claim. Neither substantive outcome changed.
- Independent readback checks complete linear response via primal/dual lifts,
  the polynomial identity, and actual original-coefficient terminal primal/dual
  certificates through indices 2568/4616 inclusive. Four new tests include
  solver/recurrence-disabled readback, regeneration, actual paths, six abstract
  controls, r=1 and 14 corruptions. The full Python suite passes; no Lean build
  or axiom audit is claimed. Initial runner import and one no-op corruption
  test were corrected; exact evidence and timings are in the validation record.
- Targeted Lai–Sprang v1 recheck on 5 November UTC/6 November Sydney; retain
  weekly review access gaps. No broad daily literature search or binary revival.
  Exact pins/caches/settings preserved; no install, dependency/runtime/security/
  schedule, sibling-checkout or user-machine change. Parent owns Raksasa sync.
  Proof, discovery bounds and limits: results/2026-11-06-corner-terminal-selector.md.
- Next seek a state-dependent selector on a reachable family that forces a
  compatible accepting parameter uniformly in the prime. Do not expand suffix
  enumeration for this fixed pair or substitute generic bridge formalisation.

## 2026-11-05 (Thursday, Australia/Sydney): even-shift short windows in Lean

- Read saved Start, recovery instructions, actual sources, current roadmap,
  recent results and the 30 October weekly handoff. Prepared env.sh/check.py
  passed before work and after refresh. Clean generated work ad0ab829 matched
  expected origin and live main; fetched ancestry checked, preserved work,
  created tracking main and FF-only current. No overlapping process found.
- Asked before coding whether the 4 November even-shift short-window premise
  of rank-four conic transport follows from the existing actual descent inputs.
  EvenShortWindow proves X^N-1 divisibility, degree<=2q+1 and 2q zero rows at
  shift 2n force zero, then proves actual 2q-by-(2q+2) stacked injectivity.
  Uses equal q/q parity budgets, full prime-field nonsquareness and the proved
  Proposition 2.3; no rank, endpoint, target or square inverse is assumed.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on an essential
  prerequisite of the ordinary conic theorem. Dimensions/projective isomorphism
  remain outside Lean. No uniform acceptance, new prime, characteristic-two
  result or priority claim. Next combine both transport laws on jointly realized
  paths; do not repeat this prerequisite or routine quotient packaging.
- Guarded default build, standard-only audit and unchanged conic regressions
  pass. Lean controls include empty/r=1, singular actual Hankel, separate p=5
  valuation and a nonzero degree-four binomial multiple with two zero rows,
  showing an extra column fails. Two diagnostic audit compilations failed
  during test setup; final audit is warning-free. No new sorry/axiom/native
  decision procedure; existing Challenge placeholder excluded from closures.
- Targeted primary-source recheck of Lai-Sprang v1 on 4 November UTC/5 November
  Sydney; reused five-day-old weekly checkpoint with its AMS/Elsevier gaps.
  No broad daily literature or binary candidate search. Exact pins, caches and
  guards reused; no installation, dependency/runtime/settings/security/schedule,
  sibling-checkout or user-machine change. Controller owns Raksasa sync.
  Statements, inputs, timings and evidence: results/2026-11-05-even-short-window.md
  and results/2026-11-05-short-window-validation.json.

## 2026-11-01 (Sunday, Australia/Sydney): the missing bordering scalar

- Scheduled 31 October 21:20 UTC. After startup, prepared env.sh/check.py
  passed; source-version binding matched the verified handoff. Read saved
  START, bootstrap recovery, actual sources and newer 30 October weekly review.
  Clean work cfea57d at expected solresol origin; fetch/ancestry/equality check,
  preserve work, create tracking main and FF-only merge. Exact pins reused.
- Asked before coding whether transverse output response repairs the fixed
  profile collision. Ordinary branch table shows no next first-square channel
  reads B11, even for arbitrary forcing/output. The actual F_5 pair agrees on
  seven full relations; its missing squares have identical tall/wide borders
  but different lines (parameters 0,4) in the common two-dimensional quotient.
  Shared (1,1) exposes the line. First-three-square, first-seven-relation and
  complete one-step first-square-response closure are explicitly retired.
- Classification: MATHEMATICAL PROGRESS on auxiliary structure through a
  stronger failed compression and ordinary quotient lemma. No uniform
  acceptance, new prime, characteristic-two result, minimality theorem,
  terminal-language separation or priority claim. This week's verification
  proves useful bridges; neither substantive outcome changed. Primitive-only
  forcing restrictions on the prior 52/37 inputs had no collision, inconclusive.
- Twelve full squares independently certified by original-coefficient preimages
  and invertible rank minors, through index576 inclusive. Readback disables
  elimination/recurrence; five new tests include the branch table's empty/r=1
  controls and ten certificate corruptions.
  Week's affine/profile certificates, 800 target identities, relevant regressions,
  default Lean build and three unchanged declaration audits pass. No Lean source
  changed; Challenge's sorry is unused. Exact commands/runtimes/guards/hashes
  and ordinary proof are in results/2026-11-01-sunday-integration.md and validation.
- Reused 30 October source/access limits; targeted LS2606.00633v1 and ANL
  1806.04478v2 §7.2 reread on 1 November. No new binary candidate or broad
  daily search. No dependency/runtime/security/credential/schedule/environment
  publication, other-repository or user-machine change. Raksasa stays paused;
  parent owns synchronization after the verified push.
- Next experiment: derive odd-digit transport of the missing quotient line,
  retaining singular charts and testing actual dependence rather than fitting
  two values. Next formal lemma: first-square branch table/B11 independence;
  do not replace substantive transport with repeated generic formalization.

## 2026-10-29 (Thursday, Australia/Sydney): proved nonvanishing and terminal detection

- Scheduled 28 October 21:20 UTC = Thursday 29 October 08:20 AEDT. Prepared
  env.sh/check.py passed before research. Clean work at 6d6f003 matched expected
  origin/main; fetched, verified ancestry, preserved work and created tracking
  main, FF current. Read saved Start, bootstrap recovery, actual source/licence,
  current roadmap/recent results and the 24 October human-literature review.
- Stated before coding: prove coefficient-row Proposition 2.3 from existing
  parity/moment machinery, then remove assumed nonvanishing from terminal
  detection. BinomialNonvanishing proves strict degree descent and nonvanishing
  for every nonzero X^N-1 multiple, all shifts, including r=1.
- TerminalDetection proves the geometric D+2 bound, exact endpoints/next row,
  actual accepted-target-to-exact-certificate/product implication, and no
  invisible vectors for rows>=columns-1 including singular Hankel blocks.
  Proposition 2.3, rank, endpoints and target existence are not assumed as axioms.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on known mathematics.
  Acceptance remains an explicit hypothesis. No uniform accepting word, new
  prime, characteristic-two advance, graph enumeration or priority claim.
  No generic affine packaging or expanded attainment search was undertaken.
- Guarded default build, 14-declaration type/standard-axiom audit, raw F_3 and
  singular controls, three focused tests and unchanged 800 original-root-sum
  target comparisons pass. Lean 4.35.0/mathlib pins unchanged; no new sorry,
  unproved axiom or native_decide. Existing Challenge placeholder is excluded
  from proof closures. No separate-kernel replay claimed. Exact inputs, ranges,
  endpoints, source hashes, commands/timings and limits are in the dated report
  and validation record. Python 3.12.14 standard library, no seed.
- Targeted Lai–Sprang v1 Proposition 2.3/descent reading on 29 October;
  weekly human-review source limits retained. No broad daily literature search
  or new binary candidate. No install/download, runtime, dependency, security,
  credential, schedule, other-checkout, user-machine or environment-publication
  change. Cloud-thread send tools unavailable; exact push state returned to parent.
- Next: state-dependent/nonlinear compatibility transport on actual correlated
  paths. Formal acceptance can now feed the product theorem; do not repeat the
  completed bridge or Wednesday's fixed-affine obstruction.

## 2026-10-28 (Wednesday, Australia/Sydney): full affine compatibility span

- Scheduled 27 October 21:20 UTC is Wednesday 28 October 08:20 AEDT. Sourced
  prepared env.sh and passed check.py before work and after refresh. Clean work
  e3044a5 matched fetched expected origin/main; preserved work, created tracking
  main and completed FF-only merge. No overlapping research process found.
  Read saved Start, bootstrap recovery, actual sources, roadmap/recent records
  and the 24 October weekly human-literature review. No installation/pin change.
- Stated full affine-slice profile closure question before coding. Checked only
  28 p=5 and 16 p=13 prefixes of existing accept/reject paths; all collisions
  had size zero, leaving mature profile closure inconclusive. Refined the
  question to a fixed proper compatibility subspace at fixed discrete labels.
- One-digit extension of 12 existing p=5 prefixes gives 52 prescribed states.
  Five actual states at phase3, capped size4, even k, next digit(1,1) have
  singleton child slices whose differences affinely span F_5^4: augmented
  determinant 1. This refutes fixed proper affine constraints depending only
  on these labels, including after any fixed invertible affine coordinate change.
- Classification: MATHEMATICAL PROGRESS through an informative failed reduction.
  No new prime, uniform accepting word, characteristic-two advance, Lean theorem
  or priority claim. State-dependent/nonlinear reductions remain possible; the
  full-slice profile closure question was not refuted. No attainment box expanded.
- Independent original root sums and ten saved two-sided system inverses prove
  local feasibility/uniqueness without elimination during readback, recurrence
  or Proposition 2.3 as an input. Largest original index 336, exact arithmetic,
  Python3.12.14 standard library, no seed. Twenty-two focused tests pass, with
  five corruption controls and existing r=1/p=13 regressions. Guarded commands
  use 180s/2GiB/12GiB limits and finish in about seven seconds altogether.
- No Lean changes/build/audit, catalogue, dependency/runtime, schedule, credential,
  other checkout or user-machine change. Targeted Lai–Sprang v1 theorem/function
  equation/Proposition 2.3 reading on 28 October retains the weekly source limits;
  no broad daily search or new binary candidate. Challenge's sorry is not used.
- Next: compatibility transport with state-dependent relation data or nonlinear
  structure that can force zero. Do not repeat the affine constraint, generic
  packaging or witness exports. Exact table/proof, inverse certificate, commands
  and limits: results/2026-10-28-compatibility-affine-obstruction.md and validation.

## 2026-10-26 (Monday, Australia/Sydney): exact target preimage and sibling obstruction

- Prepared env.sh/check.py passed exact pins, dependencies, readiness and imports.
  Clean generated work at f02f5ff matched expected origin; fetched main, checked
  ancestry/equality, preserved work and created tracking main, FF current. Parent
  verified no overlapping cloud task; no independent research process found.
  Read saved Start, README/TODO/log, actual sources, recent results and the
  24 October weekly human-literature review. No applicable AGENTS.md/.agents skill.
- Stated before coding: derive a useful one-digit terminal compatibility test,
  and test whether free primitive moments can be simplified on actual paths.
  Derived the exact N-variable branch table, uniqueness and affine quotient
  obstruction. Proved A(2q,2k)=A(q,k), A(2q,2k+1)=false, including H=1; every
  event strips canonically to odd shift. Explicit synchronized polynomial lift
  (1+X)T(X^2)/2 is separate from the existing reverse lift T(X^N).
- Strong failed hypothesis: F_5 shift313,size12 polynomial S has nonzero
  endpoints, root moments e_1, one entire original parity subsystem zero and
  the full old norm congruence, yet all opposite-parity rows fail. Both actual
  child slices are singleton and disagree. Retire one-parity-plus-norm
  sufficiency and independent-feasibility sufficiency; keep coupled class.
  Independent delegated mathematical review checked proof boundaries/arithmetic.
- Classification: MATHEMATICAL PROGRESS on auxiliary structure; no new prime,
  uniform odd-shift existence, characteristic-two advance, Lean theorem or
  novelty claim. Explicit ordinary Proposition 2.3 dependency remains.
- 800 prescribed target comparisons with independent original-root-sum affine
  matrices, empty/r=1 controls, existing p=5/p=13 neighbors/Friday paths and p=41
  odd-size recurrence control pass. New check about 4.13s; all 18 focused tests
  pass, guarded at 180s, 2 GiB disk, 12 GiB RSS. Exact Python 3.12.14 standard library,
  no seed. No Lean changes/build/audit, dependency/runtime/schedule changes,
  external host operations or routine notifications. Targeted Lai–Sprang v1
  functional equation/Proposition 2.3 verified; weekly source limits retained.
- Next: transformation of the compatibility class under a shared prefix digit
  on actual adjacent-shift squares; seek a preserved proper subspace or refute
  that reduction with existing paths. Full proof, failed hypothesis, commands,
  endpoints and limits: results/2026-10-26-terminal-target-preimage.md.

## 2026-10-25 (Sunday, Australia/Sydney): integration and four-square reconstruction

- First sourced the selected prepared env and ran check.py: pins, readiness,
  dependencies and imports passed. Clean work at 3e4a41a matched expected origin;
  fetch/ancestry checked, work preserved and tracking main created, FF current.
  Read saved Start, current source/records and the new 24 October weekly review.
  No applicable AGENTS.md/.agents skill or overlapping research run was found.
- Before coding, asked whether adjacent squares reconstruct the rectangles even
  for singular blocks. Proved distinctness from no invisible vectors, then wide
  rectangle=sum and tall rectangle=intersection. Four squares recover all eight
  relations and preserve exact transitions. Proposition 2.3 remains an explicit
  ordinary input; no Lean target or project axiom is assumed.
- Classification: MATHEMATICAL PROGRESS on auxiliary structure, with a weekly
  synthesis separating prior mathematical and verification/infrastructure work.
  No new prime, uniform terminal existence, characteristic-two advance, Lean
  theorem or priority claim. Retired hypotheses/candidates remain retired.
- Prescribed exact checks compare 8,000 components over p=3,5,13,41,17, including
  233 singular square blocks and 56 doubly singular pairs. Separate affine solver
  reconstructs 88 rectangle basis preimages from original root sums. All 26
  focused tests pass; Friday's obstruction and 2,885 lift identities reproduce.
  New identity check about 17s; all retained commands have resource guards.
  Python 3.12.14 standard library, no randomness. No Lean/dependency changes or
  Lean build claimed. Source, full diffs and supporting records inspected.
- Corrected the README's stale review-availability wording and active near-term
  programme, completed the four-square roadmap item, and retained proof limits.
  Targeted Lai–Sprang v1 Proposition 2.3 and Hofer v1 source reading only; no
  repeated broad search. No schedule, runtime, credentials or external host changed.
- Next: derive the one-digit target preimage using fixed square-root moments
  and free primitive-root moments; test known accepting/rejecting paths before
  seeking a uniform word. Formal work should serve that criterion. Full proof,
  ranges, endpoints, commands and limits: results/2026-10-25-sunday-integration.md.

## 2026-10-24 — first weekly human-research literature baseline

Read current targets at c7b2a98 and established a new/revised arXiv and primary
journal baseline. Rechecked Lai–Sprang's exact lower-bound hypotheses and the
August measure theorem's characteristic-two nonemptiness condition. Newly located
the July Selecta paper on the binary Thue–Morse wall; it concerns partial escape
of mass and reinforces an already retired candidate. Read Hofer's existing
October lead more closely; no uniform sharpness/characteristic-two resolution or
four-square reconstruction follows. Keep conditional terminal lift and uniform
existence separate. Sources, versions, access dates, reading decisions, search
checkpoint and access limitations are in
[the weekly review](results/2026-10-24-literature-review.md).
Literature/documentation work only; no new internal theorem or computation.

## 2026-09-17 (Thursday, Australia/Sydney) — first automation run

Started 08:20:56 AEST on clean, current `main` (`bd637f1`); verified origin and
completed fetch/fast-forward-only check. Read the actual Python source and
14 September literature note. No prior automation memory or Lean scaffolding
existed. The historical bound report was missing, and rank-solver claims did
not match the enumerator.

Added a pinned Lean 4.27.0/mathlib foundation proving exact certificate
soundness, finite-prefix locality through `m+d+j`, and the Hankel-kernel
formulation. Kernel-checked binary and ternary fixtures with negative controls;
no global bound or Laurent-series theorem is claimed.

Made cutoff exhaustion explicit in the enumerator and validated coefficients
against independent rational-summand root sums. Reproduced 914,975 pairs in
5.639 s; maximum defects 4,4,15 for p=5,13,17, zero unresolved inputs. Retained
six `r=1` defect-4 comparisons. Six Python tests pass; Lean build passes with
standard axioms only. Full ranges, source versions, commands, limits and build
output are in `results/2026-09-17-certificate-foundation.md` and accompanying
JSON/text records.

Primary-source recheck: Lai–Sprang v1 settles odd characteristic; the August
Badziahin–Pavlenkov–Zorin v1 still makes its characteristic-two result conditional
on a counterexample. No newer resolution found in the searched sources.

Next: exact endpoint-aware affine solver compared exhaustively to enumeration;
then use the shared stream interface for characteristic-2 experiments. Next
formal lemma: polynomial degree and the Laurent-coefficient bridge.

## 2026-09-18 (Friday, Australia/Sydney) — certified affine optimisation

Started 11:07:17 AEST on clean main at `0e1952f`; verified origin, fetched and
fast-forward checked (already current). Read actual source and prior records;
no concurrent-run marker. Revalidated the enumerator's endpoints, cutoff and
inclusive prefix semantics before adding a generic exact F_p affine solver.

Added independently checked dual obstructions for inconsistency or a forced-zero
leading coefficient. Exhaustive tiny-stream cross-checks include characteristic 2;
all 13 tests pass. Ran 7,735 degree/shift optima (d<=16,m<=64,cutoff128) in
6.807 s and independently regenerated/check-read all certificates in 0.843 s.
Lai–Sprang maxima for p=5,13,17,41 are 4,4,15,8; no auxiliary-bound violation,
and p=17 sharpness remains unobserved. Binary Thue–Morse, paperfolding and
Rudin–Shapiro maxima are 15,8,7, with explicit primal and dual witnesses.
Zero unresolved inputs; finite results only, no global or novelty claim.

Rechecked primary versions Lai–Sprang v1, Badziahin–Pavlenkov–Zorin v1 and
Robertson v3. No later characteristic-two resolution found in searched sources.
Detailed inputs, stream conventions, commands, runtimes and limitations are in
`results/2026-09-18-rank-experiments.md`; JSONL retains every certificate.
Next: formalise dual soundness/polynomial endpoints, then investigate dyadic
binary witness families and p=17 coefficient gaps. No Lean changes this run.

## 2026-09-19 (Saturday, Australia/Sydney) — Lean dual soundness

Started 08:21:19 AEST on clean main at df2ae5f; origin verified, fetched and
fast-forward-only checked, already current. No concurrent-run marker. Read
prior records and actual sources; revalidated inclusive cutoff, endpoint and
rank/certificate semantics. Corrected one stale enumerator module comment.

Proved both dual obstruction formats sound over a commutative semiring. The
combined checker proves attainment and a nonzero coefficient by j for every
normalised admissible multiplier at fixed d,m; tail locality extends the result
to all streams agreeing through m+d+j. Gaussian elimination is not trusted.
Kernel-checked three saved instances (binary optimum, forced endpoint, F_17
degree-zero gap), five negative controls, and their arbitrary-tail extensions.
All 18 printed axiom reports use standard axioms only; no sorry, new axioms or
native_decide. Lean build succeeds (1,129 jobs); all 13 Python tests pass
(0.839 s), including all saved certificates and the r=1 comparison. Deterministic
export regeneration matches all three Lean fixtures.

Rechecked Lai–Sprang v1, Badziahin–Pavlenkov–Zorin v1 and Robertson v3; no later
characteristic-two resolution found in searched primary sources. No new infinite
conclusion: this certifies finite optima, not a main-conjecture counterexample or
the auxiliary N-bound. Named infinite stream identity, scalar normalisation,
polynomial degree and Laurent-series bridges remain unfinished. Detailed commands,
versions, module runtimes and scope are in
results/2026-09-19-dual-certificate-soundness.md. Next formal increment: scalar
normalisation and polynomial endpoints; Sunday integrates the current evidence.

## 2026-09-20 (Sunday, Australia/Sydney) — integration and sharp degree-zero gaps

Started 08:20:39 AEST on clean main at d11a5d2; verified origin, fetched and
fast-forward-only checked, already current. No prior run lock. Audited actual
source, endpoint/cutoff/rank semantics, dated results and finite Lean scope.

Recorded an elementary proof from the coefficient support formula that for
every r>=2 the maximum degree-zero defect over all shifts is exactly N:
the upper bound follows from supported indices 1 modulo N, and R=1,m=5N+1
attains j=N. For p=17 this is m=81,j=16, outside the previous shift box.
This is an ordinary proof, not yet formalised in Lean; the all-degree auxiliary
upper bound remains a hypothesis, and no novelty is claimed.

Added a deterministic exact witness runner and independent root-sum readback.
Seven prescribed primes cover r=2,...,8; exhaustive p=17,d=0,m<=128 checks all
129 shifts with no unresolved cases, first attainment at 81. Runtime 0.146 s.
Retained the six r=1 comparisons. All 15 Python tests pass (1.215s), including
new cutoff and certificate-mutation controls; all 7,735 prior certificates verify.
Lean build passes (1129 cached/replayed jobs, 4.874 s); three exports still match,
18 standard-only axiom reports, and both recent hash manifests pass 19 entries.

Rechecked Lai–Sprang v1, Badziahin–Pavlenkov–Zorin v1 and Robertson v3; no later
characteristic-two resolution found in the searched primary sources. Integrated
finite/formal limits and retired the now-unneeded degree-zero shift search.
Next: characteristic-2 dyadic recurrences and p17 positive-degree shifts 65..256;
formal scalar normalisation/polynomial degree, then named-stream gap lemma.
Full proof, commands, ranges, limits and retained validation output accompany
results/2026-09-20-sunday-integration.md.

## 2026-09-21 (Monday, Australia/Sydney) — Thue–Morse dyadic family

Started approximately 08:21:51 AEST on clean main at 4b4be05. Origin verified,
fetch/fast-forward-only check current, no concurrent marker or experiment.
Read prior records and audited enumerator/affine/certificate semantics: both
endpoints, inclusive cutoff, unresolved prefixes and independently checked duals.

Proved by binary carries that for L=2^k, R=(1+t)(1+t^L), m=2L-1,
the first index is exactly j=3L for every k>=0. Thus defects 2L-1 diverge
and products 2^(1-2L) tend to zero. This binary Thue–Morse stream is retired
as a t-adic counterexample candidate. Ordinary proof, not yet Lean; no novelty
claim, consistent with prior number-wall literature. The general characteristic-2
frontier and auxiliary odd-characteristic all-degree N-bound remain unfinished.

Added checkpointed sparse witnesses k=0,...,12, independent recursive readback,
and six affine optimum certificates k<=5. All 13 witnesses resolve, maximum
defect 8191; runtime 0.096070s, Python 3.9.6, no randomness. All 19 tests pass in 1.519s,
including the prior 7735 certificates and r=1 comparisons, plus adjacent identities,
sparse/dense/cutoff checks and 10 corruption controls. Three existing Lean exports
match; no Lean source changes or build today. Primary versions rechecked, no
later characteristic-2 resolution found in the scoped searches. Related product
series were explicitly distinguished from the digit-parity encoding.

Full proof, sources, ranges, limitations and commands are in
results/2026-09-21-thue-morse-dyadic.md, with JSON witnesses/validation.
Next: Tuesday polynomial endpoints/scalar normalisation; Wednesday p17 positive
degrees and larger shifts, then informative remaining binary recurrence profiles.

## 2026-09-22 (Tuesday, Australia/Sydney) — polynomial normalisation

Started approximately 08:22:21 AEST on clean main at d3f259f. Verified origin,
fetched and fast-forward-only checked (already current); no competing lock or
experiment. Audited the actual enumerator, affine solver, independent checker,
truncation/endpoints, prior results, tests and Lean sources.

Proved nonzero scalar invariance of exact certificates and first indices over
all fields. Normalising the constant term to 1 now formally extends a checked
optimum to every multiplier with both endpoints nonzero. Built the mathlib
polynomial bridge: coefficient recovery, degree, exclusion of X divisibility,
reconstruction of every bounded-degree polynomial, and optimality quantified
over actual degree-d polynomials. Includes degree zero and characteristic two.
Kernel-checked F_3 scaling/zero-scalar controls and saved F_2/F_17 polynomial
corollaries. No Laurent or infinite-stream identification is assumed.

Final lake build passes (1322 jobs, 17.559s); 30 axiom reports use only propext,
Classical.choice and Quot.sound. No sorry, admit, added axioms or native_decide.
Lean/mathlib v4.27.0 pins unchanged; reused sources and Apache-2.0 licence read.
All 19 Python tests pass (1.604s), including all 7735 saved dual certificates,
root-sum validation, r=1 comparisons and prior regression families. Three Lean
exports match. No new search boxes were run or infinite claims inferred.

Rechecked primary Lai–Sprang v1, Badziahin–Pavlenkov–Zorin v1 and Robertson v3.
No later characteristic-two resolution found in scoped searches; odd main case
remains settled, auxiliary all-degree N-bound remains a hypothesis. Report,
source/version boundaries and command output are retained under
results/2026-09-22-polynomial-normalisation.md and accompanying JSON/text files.
Next: Wednesday p17 positive-degree shift extension; Thursday named stream
identities and Laurent coefficients. Polynomial endpoints/normalisation are done.

## 2026-09-23 (Wednesday, Australia/Sydney) — certified rank extensions

Started approximately 08:20:29 AEST on clean main at f60f3de; verified origin,
fetched/fast-forward-only checked, no competing lock/process. Read prior records
and actual enumerator/affine/checker source. Inclusive cutoffs, unresolved
accounting, normalisation, both endpoints and independent dual semantics verified.

New checkpointed experiment checks p17 d1..16,m65..256 (3072 optima) and binary
Rudin–Shapiro d17..32,m0..128 (2064), cutoff128. All 5136 independently verified,
none unresolved. p17 maximum16 at d16,m147,j32, R=1-t^15+t^16; no finite violation
of N-bound. Binary maximum15 at d25,m111,j40, R=(1+t)(1+t^8+t^16+t^24),
suggesting a dyadic family with the prior spacing4 witness. No all-scale claim.

Python3.11.6, no randomness, standard library; search5.495118s, initial
readback0.518003s. All22 tests pass1.372s, including old7735 certificates,
root sums, r1 comparisons, ten new corruption/completeness controls, exact cutoff
versus unresolved cutoff and readback with elimination disabled. Three Lean
exports match; no Lean changes/build today. Complete records/report/validation
retained under results/2026-09-23-extended-rank*, with a SHA256 manifest.

Primary Lai–Sprangv1, BPZv1, Robertsonv3 and Garrett–Robertsonv2 refreshed;
no later characteristic2 main resolution found in scoped primary searches.
Odd main case remains settled; auxiliary global N-bound remains a hypothesis.
Next: Thursday stream identities/Laurent bridge; Friday bounded tests and
recurrence derivation for the proposed Rudin–Shapiro family, then investigate
whether the p17 three-term witness extends to other N. No novelty claimed.

## 2026-09-24 (Thursday, Australia/Sydney) — named binary stream

Started approximately 08:21 AEST on clean main at 7bbd69c. Origin verified;
fetched and fast-forward-only checked; no competing lock/process. Read the
roadmap, recent records and actual enumerator/affine/checker/stream code.
Inclusive truncation, both endpoints and independent dual semantics validated.

Added BinaryStream.lean: infinite binary digit parity using mathlib Nat.digits,
even/odd recurrences, uniqueness, and adjacent-difference recurrences for all n.
Proved the saved degree-nine prefix agrees through inclusive index48; transferred
its checked exact index24 and optimum at shift15 to the infinite named stream,
including arbitrary endpoint-nonzero vectors and actual degree-nine polynomials.
Convention controls check a0=0 and disagreement with the padded prefix at49.
No all-scale dyadic, valuation-expression or Laurent norm theorem is claimed.

Final lake build passes1324 jobs20.250s with no warnings. All39 axiom reports
(nine new) use only propext/Classical.choice/Quot.sound. No sorry/admit/added
axioms/native_decide. Pins remain Lean/mathlib4.27.0; digit sources and Apache2
licence inspected. All22 Python regressions pass1.355s; three saved Lean exports
match0.095s. Python3.11.6, no randomness. No new search boxes or solver changes.
Report/build/validation/hash retained under results/2026-09-24-*.

Primary Lai–Sprangv1, BPZv1, Robertsonv3 and Garrett–Robertsonv2 rechecked;
no later characteristic-two main resolution found in scoped searches. This is
formal progress on a retired binary regression baseline, not a new counterexample
or proof of the auxiliary odd-characteristic global N-bound. Next Friday:
bounded Rudin–Shapiro dyadic family; Saturday named Lai–Sprang/Laurent bridge,
or derive the binary valuation identity from today's recurrences.

## 2026-09-25 (Friday, Australia/Sydney) — Rudin–Shapiro dyadic family

Started approximately 08:20:30 AEST on clean main at cdff75f. Verified origin,
fetched/fast-forward-only checked, no competing marker/process. Read prior
records and actual enumerator/affine/checker sources; both endpoints, inclusive
truncation, unresolved accounting and independent dual semantics remain valid.

Proved by binary-block concatenation that R=(1+t)(1+t^L+t^(2L)+t^(3L)),
m=14L-1 has exact j=5L for every L=2^k, k>=0. Four blocks cancel their internal
and boundary contributions; adjacent differencing reduces to five binary pairs.
Defect 2L-1 is unbounded, so this binary Rudin–Shapiro stream is retired as a
t-adic counterexample candidate. Ordinary proof, not Lean, with no novelty claim.
At L=1 the polynomial cancels to 1+t^4. Complemented encoding also works;
signed Rudin–Shapiro reduced modulo 2 would be a different, constant stream.

Checkpointed 13 sparse witnesses k=0..12 and five exact affine optima k=0..4,
independently read back using recursive coefficients and primal/dual checks.
All resolve; largest defect 8191 and inclusive index 90112. Python 3.9.6, standard
library, no randomness; generation 0.246678s/readback 0.110007s. All 27 tests pass
2.376s, including all 12871 old optimality certificates, root sums/r1 comparisons,
new block identities, cutoffs, locality and 11 corruption controls. Readback
passes with generation/elimination disabled; three Lean exports match. No Lean
changes/build today. Full proof, exact data, validation and SHA256 manifest are
retained under results/2026-09-25-*.

Primary Lai–Sprang v1, BPZ v1, Robertson v3, Garrett–Robertson v2 rechecked;
Sobolewski 2204.05287v2 verifies the binary pattern-parity encoding. No later
characteristic-two main resolution found in scoped searches. The auxiliary
all-degree Lai–Sprang N-bound is unchanged. Next Saturday: named Lai–Sprang or
Laurent coefficient bridge; next computation: test the p17-inspired three-term
family at other N. Do not repeat retired TM/RS scale expansion as new research.

## 2026-09-26 (Saturday, Australia/Sydney): named Lai–Sprang support stream

- Clean main at f4c3a4d fetched/FF-only checked against the correct origin; no
  competing run. Read prior records and actual enumerator, rank, independent
  checker and Lean sources. Truncation, endpoints and dual semantics remain valid.
- Added LaiSprangStream.lean: total odd-part function, all-index dyadic invariance,
  saved F_17 prefix identity and optimum at d=0,m=17,j=15. Kernel-checked sharp
  F_17 R=1,m=81,j=16 and r=1 F_3 R=1+t^2,m=2,j=6 directly. Root-sum equality,
  Laurent norms and all-shift/global bounds remain separate formal obligations.
- Corrected README and yesterday's report: Rudin–Shapiro's qualitative t-LC
  follows from published quadratic-series results. Primary versions rechecked;
  no later characteristic-2 resolution found in scoped queries, no novelty claim.
  Added rational/quadratic screening to roadmap; historical hash snapshot retained.
- Full Lean build passes in 16.001997s, 1325 jobs, no warnings; 48 standard-only
  axiom reports, nine new, no proof bypasses. All 27 Python tests pass in 3.072s,
  including 12,871 retained optima, root sums and r=1 controls. Three exports
  match; all 12 old hashes passed before today's edits. Pins unchanged at 4.27.0.
- Report/build/validation/hashes retained as results/2026-09-26-*. Next: Sunday
  integration, then generic degree-zero/Laurent bridge and Monday's three-term
  auxiliary experiment. No new finite search boxes.

## 2026-09-27 (Sunday, Australia/Sydney): quadratic screening integration

- Started approximately 08:20 AEST on clean main at a1d683c. Correct origin,
  fetch/FF-only current, no competing marker/process. Re-read enumerator,
  affine solver, independent oracles and finite/named Lean sources; inclusive
  truncation, both endpoints, unresolved cutoffs and dual semantics remain sound.
- Added exact supplied-quadratic-relation screening modulo x^M over F_2.
  Five encoding cases through index1023 independently read back using recursive
  coefficients and full Cauchy convolution. Four zero residuals; signed RS
  reduction rejected at coefficient3. No infinite identity follows from a prefix.
- Recorded ordinary all-index recurrence derivations for TM, paperfolding and
  RS, and the published quadratic-series exclusion. Explicitly retire paperfolding
  alongside TM/RS. This is integration of known results, not a novelty claim.
  A flipped coefficient64 passes precision64 and fails precision65 in tests.
- All31 Python tests pass2.976s, including1920 exhaustive tiny residual comparisons,
  corruption/completeness controls and12871 saved optima. Three exports match.
  Cached/replayed Lean build passes1325 jobs6.723141s;48 standard-only axiom
  reports, no proof bypasses, pins unchanged. Python3.9.6, seed null; screen
  generation0.005052s/readback0.199281s. All15 prior hashes passed before edits.
- Primary frontier and quadratic sources refreshed; no later characteristic-two
  resolution found in scoped primary searches. Finite/formal status table and
  exact output/validation/build/hash retained under results/2026-09-27-*.
  Auxiliary global N-bound unchanged, r1 comparisons retained. Next Monday:
  three-term Lai–Sprang family at other N; Tuesday: Laurent coefficient bridge
  then generic degree-zero support/attainment. Do not expand retired baselines.

## 2026-09-28 (Monday, Australia/Sydney): three-term family and exception

- Clean main at 302575f; correct origin, fetched/FF-only current, no competing
  run marker/process. Audited enumerator, affine solver, independent root sums
  and cutoff/endpoint/dual semantics; no existing solver changes were needed.
- Added checkpointed sparse-family experiment in 11 prescribed r>=2 fields,
  six r=1 comparisons and eight fixed degree/shift primal/dual optima. Independent
  dense root-sum readback verifies all17 witnesses/eight optima; no unresolved.
- R=1-t^(N-1)+t^N,m=9N+3 fails at N4 with j1; a_40-a_43+a_44=-2 proves
  failure for every r2 prime (ordinary argument, not Lean). At p5,13,29 the
  fixed d4,m39 optimum is j4. Retire the all-r>=2 family extension only.
- Eight prescribed r>=3 fields spanning N8..256 attain j2N and defectN.
  Optima certified only at N<=32; no all-r identity or global auxiliary bound.
  Kept p3,7,11,19,23,31 comparison defect4. No main-conjecture novelty claimed.
- All36 tests pass3.571s (3.721549s subprocess), including12871 old optima,
  512 tiny new cases, cutoffs/locality and15 corruption/coverage controls.
  Three Lean exports match0.090563s. Python3.9.6, seed null, generation0.024602s,
  independent readback0.441491s. No Lean source changes/build today.
- Primary Lai–Sprang2606.00633v1, BPZ2608.22078v1 and Robertson2307.00955v3
  rechecked28Sep; no later characteristic-two resolution found in scoped searches.
  Report, raw evidence, validation and hashes retained under results/2026-09-28-*.
  Next: generic r>=3 support identity; Tuesday Laurent coefficient bridge then
  generic degree-zero support. Global N-bound and characteristic2 remain separate.

## 2026-09-29 (Tuesday, Australia/Sydney): actual Laurent coefficient bridge

- Clean main at 6a71610; origin verified, fetched/FF-only current, no competing
  run. Audited actual enumerator, affine solver, independent readback and tests;
  inclusive cutoff, endpoints, unresolved and diagnostic-rank semantics valid.
- Added LaurentBridge.lean: embed streams in mathlib Laurent series with x=t^(-1),
  prove actual product coefficients equal the finite formula, identify polynomial
  evaluation, transport exact certificates/Hankel equations and all-polynomial
  optimality. Generic coefficient identity over commutative semirings.
- LaurentExamples.lean transports named binary j=24, F_17 j=16 and F_3 r1 j=6;
  binary degree-nine polynomial optimum and five boundary/convention controls.
  No full-product order, norm exponent or original root-sum equality assumed.
- Full Lean build: 2,206 jobs passes in 30.620815s, no warnings;
  60 axiom reports (12 new), standard axioms only, no proof bypasses. Pins unchanged
  4.27.0; inspected mathlib Laurent/Hahn/polynomial sources and Apache 2.0 licence.
- All 36 Python tests pass in 3.572842s subprocess, Python 3.9.6;
  three saved exports match in 0.094519s. No new search boxes,
  seed null. All 12 previous hashes passed before edits; historical manifest kept.
- Primary LS 2606.00633v1, BPZ 2608.22078v1, Robertson 2307.00955v3 refreshed;
  no later characteristic-two resolution found in scoped searches. No global
  auxiliary N-bound or novelty claim. Report/build/validation/hash retained.
- Next computation: prove/refute r>=3 three-term cancellation, retaining r2 failure.
  Next Lean: strictly positive fractional-part order, then norm/product exponent;
  generic degree-zero support and root-sum identification remain separate.

## 2026-09-30 (Wednesday, Australia/Sydney): generic three-term attainment

- Clean main at 3aaf7e7; correct origin, fetched/FF-only current, no competing
  run marker/process. Audited actual enumerator, affine solver, independent root
  sums and tests; inclusive cutoff, endpoints, dual and unresolved semantics hold.
- Ordinary proof for every r>=3: exactly five support points in [9N+4,12N+3]
  yield four cancellations and terminal -N/2. R=1-t^(N-1)+t^N,m=9N+3 has
  exact j=2N and defect N. Not Lean, global upper bound, generic optimality,
  characteristic-two progress or established novelty. r=2 failure retained.
- Added integer interval enumeration and complete cancellation records. Independent
  dense readback checks seven existing scales; root sums check every interval
  coefficient in 11 existing fields. No expansion of the old witness search.
- All 41 Python tests pass in 3.448s (3.560635s subprocess), including 3,280 tiny
  support intervals, nine corruption controls, 12,871 old rank optima, r=1 comparisons.
  Three saved Lean exports match in 0.093744s. New readback 0.046398s; old 17 witnesses
  and 8 optima readback 0.485012s. Python 3.9.6, seed null; no Lean edits/build.
- Primary LS 2606.00633v1, BPZ 2608.22078v1, Robertson 2307.00955v3 refreshed;
  no later characteristic-two resolution found in scoped searches. Report,
  partitions, validation and hashes retained as results/2026-09-30-*.
- Next computation: exact binary number-wall profiles, independent tiny determinant
  checks and comparison to endpoint-aware rank certificates. Thursday: fractional
  part order/norm bridge. No need for more three-term scale expansion.

## 2026-09-30 follow-up: research direction revised

At the user's request, updated the automation prompt and repository roadmap
following the progress assessment. Prioritise structural progress on the all-degree
N-bound or literature-screened characteristic-two constructions. Require an exact
question and a decision-relevant outcome before new tooling or formalisation.
Removed the daily artifact quota; a bounded unsuccessful attempt should be reported
as such. Separate mathematics from verification/infrastructure and maintenance.
Number-wall tooling is conditional, and more attainment/retired-stream examples
are not standalone objectives. Schedule, model and weekly work pattern remain.
This is a planning change, not a mathematical increment; documentation diff and
automation readback were checked. No code or proof changed; tests were not rerun.

## 2026-10-01 (Thursday, Australia/Sydney): fractional-part/product bridge

- Stated question before implementation: transport an exact positive index to
  fractional-part order, base-two size and polynomial Littlewood product, enabling
  a future structural all-degree lower-bound proof. Clean main at 12e8a05;
  origin verified, fetched/FF-only current, no competing run marker/process.
- Proved strict positive-part order and size; actual polynomial degree/trailing
  degree identify the factors for Q=t^m R with nonzero endpoints. Exact
  certificates now give product 2^(d-j). Size is an explicit real function,
  not an installed norm instance; root-sum identification remains separate.
- Proved product >=2^(-N) iff a nonzero fractional coefficient occurs by d+N,
  without assuming an exact index exists. This identifies the structural target;
  it does not prove that target for Lai–Sprang. Zero-part/pole/constant/index/sign
  controls and existing F_17 and r=1 F_3 product regressions pass.
- Full Lean build passes 2,208 jobs in 6.881132s, no warnings; 73 axiom reports
  (13 new), all standard-only. No proof bypass tokens; pins unchanged. Inspected
  relevant mathlib definitions and Apache-2.0 licence. No Python/solver changes,
  no expanded search; Python tests not rerun. Final build/validation/report saved.
- Rechecked LS2606.00633v1 and BPZ2608.22078v1 primary pages on 1 October;
  no new candidate or comprehensive frontier search. Odd main result remains
  settled; characteristic two and the auxiliary all-degree bound are unchanged.
- Classification: verification/infrastructure progress. Next: attempt parity-split
  descent for a vanishing window of d+N rows, tracking shifts and endpoints;
  formalise a useful structural reduction, not more routine bridge examples.

## 2026-10-02 (Friday, Australia/Sydney): factor-aware parity descent

- Clean main at 6367d45; verified origin, fetched and fast-forward-only checked
  (already current), no competing run marker/process. Read automation memory,
  README/TODO, recent records and relevant actual stream/solver/checker sources.
- Stated the parity-descent question and decision criteria before coding.
  Ordinary proof: if a nonzero degree-d multiplier has d+N zero rows, then
  t^N+1 divides it and d>=N(N-1). Thus j-d<=N holds for every shift when
  d<N(N-1). The invariant is divisibility by F_s=(t^N-1)/(t^s-1) with
  surplus s; both s and degree halve. No endpoint assumption on children.
- Descent ends at an F_1-multiple with deg S+1 zero rows. The terminal
  cross-convolution can lack one Vandermonde moment. No all-degree proof;
  the actual r=1 violation descends to S=1+t,M=1. The r>=2 terminal statement
  remains a sufficient, unproved target; reverse implication is not claimed.
- Exact independent root-sum parity and cross-moment identities checked.
  Targeted terminal screen: p=5,13,41,17, quotient e=0..2N, m=0..16N,
  cutoff e+N+1. Every primal/dual checked independently; no violation or
  unresolved case among 11,844 inputs. This finite agreement is inconclusive.
  Python3.9.6, seed null, combined checker runtime17.03708225s.
- Existing 41 Python tests pass3.543s. No solver edits, Lean edits or Lean
  build. Full proof/checker/output retained in results/2026-10-02-* and
  search/lai_sprang_descent_check.py; full diff inspected.
- Primary LS2606.00633v1 Section3 and BPZ2608.22078v1 refreshed2Oct.
  Explicit attribution to LS parity/Vandermonde/nonsquare method; novelty
  not established. Scoped frontier search found no later characteristic-two
  resolution; no binary candidate or retired-stream search was undertaken.
- Classification: mathematical progress from the all-shift structural proof.
  Next: recover the terminal missing moment using linked parity factors or
  expose lost sibling compatibility. Formal target: factor-aware descent and
  its degree cutoff, not another norm bridge or attainment example.

## 2026-10-03 (Saturday, Australia/Sydney): Lean root-moment rigidity

- Clean main at 0b73170; correct origin, fetched and fast-forward-only current;
  no competing lock/process. Read prior memory, roadmap, ordinary descent proof
  and actual stream/checker/Lean sources. Stated exact moment-rigidity question
  before implementation, with the degree cutoff as its downstream purpose.
- ParityDescent.lean proves H consecutive root moments force t^H+1 into both
  parity quotients. Proved prime-field nonsquareness from p-1=2H times an odd
  number, geometric-factor nonvanishing and the resulting common child factor.
  Arbitrary starting exponent, polynomial degrees and constant terms allowed.
- Generic root enumeration and the moment equations remain explicit hypotheses;
  these are discharged concretely for the F_5 instantiation, apart from its
  moment premise. Root enumeration, odd-subsequence identity, cross-convolution,
  exact row budgets and full iteration still need formalisation. The ordinary
  d<N(N-1) cutoff is not yet a Lean theorem; all-degree N-bound unchanged.
- F_5 boundary theorem: U_0=t-1,U_1=0 gives weights 1,4 at roots 2,3; moment
  zero vanishes but moment one does not, and t^2+1 is not a factor. This only
  refutes the weakened moment lemma, not the linked terminal stream statement.
  The existing r=1 terminal comparison remains relevant; no binary search.
- Full lake build passes 2,212 jobs in 10.985925s without warnings. All 85 axiom
  reports (12 new) are standard-only; no proof bypass tokens. Pins unchanged;
  actual mathlib sources and Apache-2.0 licence inspected. Python/certificates
  unchanged and not rerun. No finite search, seed or timeout inference.
- Primary LS2606.00633v1 Section 3 and BPZ2608.22078v1 refreshed 3 October;
  no comprehensive frontier search or novelty claim. Report, build and validation
  saved as results/2026-10-03-*. Complete source/documentation diff reviewed.
- Classification: verification/infrastructure progress on the structural path.
  Next formal step: derive moments from the named stream's parent window.
  Next mathematical step: recover the terminal missing relation or expose lost
  sibling compatibility; Sunday's review should not expand routine boxes.

## 2026-10-03 (Saturday, Australia/Sydney): archival release and project registration

- Published v0.1.0, *Root-moment rigidity for the Lai-Sprang Littlewood series
  in Lean 4*, at https://doi.org/10.5281/zenodo.23117611. Frozen source commit
  c80ad56b177bad7eb4d91a64388f5f2a58e7a4f1; annotated tag v0.1.0 pushed.
  The development repository remains private; the archived source is public
  under Apache-2.0 with attribution and extensive Codex-use disclosure.
- Release validation: full Lean build, standard-only axiom reports, 41 Python
  tests and the existing exact descent checks passed; details and source hashes
  are in releases/v0.1.0-validation.json. This repeated validation supports
  publication and does not constitute new mathematical progress.
- Confirmed the unauthenticated Zenodo API reports a submitted, open record;
  all three public file downloads match the uploaded files byte for byte.
  Source ZIP SHA-256: ab5876bb36945a62c35934318d0e1ec93210550c628f6cc9657d490bfb769372.
- Lean community registration: https://github.com/leanprover-community/project-intentions/issues/49.
  Also registered the p-adic machine-learning, Scholz-Brauer and NP-hardness
  projects as issues 50, 51 and 52. Their public issue records exist, but the
  registry bot did not put them on its board because the API could not apply
  the required intention label. Maintainer assistance requested once on #49.
- Classification: verification/infrastructure progress and dissemination.
  No first-formalisation priority, full Lean degree-cutoff theorem or new
  main-conjecture result is claimed. Next research steps remain the named-stream
  window-to-moment formal bridge and the terminal missing-relation question.

## 2026-10-04 (Sunday, Australia/Sydney): linked terminal obstruction

- Clean main at 1555311; correct origin, fetched/FF-only current; no competing
  run marker or repository process. Read prior automation memory, roadmap,
  recent reports and actual stream, parity, solver/checker and Lean sources.
  Sydney is now on AEDT (UTC+11). Stated the linked-moment question before coding.
- Ordinary proof: terminal linked weights simplify to 2(V_0^2-t V_1^2).
  Exact row budgets supply H moments at even shifts, forcing t^N+1 into V;
  odd shifts m=2n+1 supply H-1 and leave V_0^2-t V_1^2=C t^(-n) modulo
  t^H+1. The next moment is -NC. No indefinite descent or global bound follows.
- V=1,m=1 satisfies all retained moments and has missing moment -N for every
  r>=2. Its original first stream row is H(r-1), nonzero. This retires the
  linkage-only completion, not the sufficient terminal-window claim. The actual
  r=1 terminal failure remains 0,0,2 over F_3. No new characteristic-two result.
- Small exact checker verifies linked identities, both row-budget parities,
  the entire F_5 residue kernel for c=0,...,7, and independent root-sum readback
  of prescribed examples. Python3.11.6, seed null; no expanded search or timeout
  inference. All-r statements are ordinary proofs, not finite extrapolations.
- Existing 41 Python tests pass in 6.602s (6.998537s subprocess); cached/replayed
  full Lean build passes 2,212 jobs in 4.785360s. No Lean, dependency or solver
  changes. Exact output and validation retained in results/2026-10-04-*.
- Primary LS2606.00633v1 and BPZ2608.22078v1 refreshed; scoped search found no
  later characteristic-two resolution, with noisy results and no absence claim.
  Revisited quadratic/unbounded-window sources; retired binary streams stay
  retired. No novelty claim. Existing Friday cutoff and Saturday formal limits
  remain accurate; weekly evidence separated from infrastructure/dissemination.
- Classification: modest mathematical progress on the auxiliary obstruction;
  Sunday regressions are verification. Next: retain original parity boundary
  rows or sibling compatibility to constrain C, not further moment-only examples.
  Formal path: named-stream/root enumeration and parent-window moment derivation.

## 2026-10-05 (Monday, Australia/Sydney): reverse terminal lift

- Clean main at 8941989; correct origin, fetched/FF-only current; no competing
  lock/process. Read prior automation memory, roadmap, recent proofs and actual
  stream, parity, affine and independent-oracle sources. Stated the original-row
  versus missing-scalar question before coding and the reverse-lift test before
  implementing it. No superseded odd-characteristic or retired-binary search.
- Ordinary proof: if F_1|S, then S(t^(2^i)) has nonzero rows only at multiples
  of 2^i, reproducing S there, for every i=0,...,r. At aligned shifts the first
  index scales exactly. The scale endpoint and full factor are essential.
- Lai–Sprang Proposition 2.3 implies terminal first index <=deg S+2 by applying
  t-1; any terminal failure has equality and nonzero constant term. Its reverse
  lift attains defect 2N. Together with 2 October descent, the terminal claim
  is equivalent to the all-degree N-bound. For fixed p with r>=2, maximum defect
  is either N or 2N. This constrains the optimum, not all individual defects.
- Original parity rows plus minimal degree localise any terminal counterexample
  to odd shift with C!=0 and quotient coprime to t^N+1. The zero odd-child
  case uses Proposition 2.3 directly. No proof that the remaining rows force
  C=0, no selected dichotomy branch, no characteristic-two result or Lean theorem.
- Deterministic prescribed checks: 2,885 reverse-lift identities, five quotient
  vectors including a zero constant, p=3,5,13,41,17, all scales through r and
  rows 1,...,4N+1, independent root-sum readback. Negative controls exceed the
  scale or omit factors; actual r=1 comparison retained. Maximum original
  index 481 including controls. Python 3.9.6, seed null, no optimiser/search.
- Existing 41 Python tests pass in 3.408s (3.515412s subprocess). Exact check output
  and runtimes in results/2026-10-05-terminal-lift-check.json and validation JSON.
  No Lean/dependency change or build. Complete source/proof/document diff reviewed.
- Primary LS2606.00633v1 Proposition 2.3/Section 3 and BPZ2608.22078v1 refreshed
  5 October, with quadratic/unbounded-window references. Scoped searches found no
  later characteristic-two resolution but were noisy; no absence/novelty claim.
- Classification: mathematical progress on the auxiliary proof obstruction.
  Next: original odd-shift rows with nonzero residual scalar; a genuine terminal
  witness now suffices without a sibling-compatibility check. Formal next step
  remains the named-stream/window-to-moment bridge enabling the degree cutoff.

## 2026-10-06 (Tuesday, Australia/Sydney): Lean named-stream root formula

- Clean main at 4fcb9c0; correct origin, fetched/FF-only current, no competing
  lock/process. Read prior automation memory, roadmap, recent ordinary proofs
  and actual stream/descent/checker/Lean sources. Stated the exact root-formula
  question, unresolved bridge and decision criteria before implementation.
- RootStream.lean proves uniform primitive-root existence, H distinct roots of
  X^H+1, their completeness and power-sum formula. It identifies every odd
  coefficient of the named support stream with that root sum, including u=0.
- Polynomial-filter corollary gives E_P(n)=sum_i z_i^n P(z_i) for arbitrary
  polynomials and shifts, including zero polynomials/constant endpoints. Exact
  inclusive index 2(n+natDegree P)+1; no truncation or finite extrapolation.
  Only N dividing p-1 is needed here. Maximal 2-adic valuation is required
  later for nonsquareness. The r=1 comparison remains within the theorem.
- Full lake build passes 2,214 jobs in 18.452428167s without warnings; 95 axiom
  reports (10 new) standard-only, project proof-bypass scan clean. Pins unchanged;
  actual mathlib primitive-root/cyclic/evaluation sources and Apache-2.0 licence
  inspected. No Python edits, tests rerun, finite search or certificate exports.
- Primary LS2606.00633v1 functional equation/Section 3 and BPZ2608.22078v1
  refreshed 6 October. No comprehensive frontier/novelty search, new binary
  candidate or main-conjecture claim. Report/build/validation retained as
  results/2026-10-06-*. Complete source and supporting-record diff inspected.
- Classification: verification/infrastructure progress on the auxiliary proof
  path. Root enumeration/formula gap closed; full window-to-moments derivation,
  degree/shift descent and iteration still unformalised. The all-degree bound,
  terminal scalar obstruction and N-or-2N decision remain unresolved.
- Next formal step: parity splitting, cross-convolution and exact row budgets
  supplying H moments. Next computation: original odd-shift terminal rows with
  C!=0 and coprime quotient; do not repeat enumeration or routine finite boxes.


## 2026-10-07 (Wednesday, Australia/Sydney): user-requested proof catalogue and publication

- Follow-up to the user's publication request, separate from the scheduled
  computational run. The scheduled run stopped safely on this work's dirty
  checkout; its blocker does not represent a failed mathematical experiment.
- Reviewed tracked paths and all reachable history before publication:
  312 objects, 205 unique blobs, 4,410,122 blob bytes. Credential-pattern and
  manual content review found no publication blocker; this is not a guarantee
  that pattern matching detects every possible secret. GitHub had no Actions
  runs or open pull requests. Apache-2.0 licence, attribution and AI disclosure
  already existed. Ignored local research material remains untracked.
- Made solresol/function-field-littlewood public under the user's instruction.
  Confirmed public visibility through the unauthenticated GitHub repository API.
- Added formalization.yaml using upstream v0.4, theorem-catalogue.yaml and
  THEOREMS.md. Nine curated groups cover sixteen selected declarations, with
  assumptions, exact Lean-reported types, source commits/hashes, axioms,
  archive coverage and explicit open/unformalised targets. No firstness claim.
- Reproducible declaration audit: lake env lean verification/CatalogueAudit.lean
  passed in 34.618573s. All sixteen types and axiom reports match the catalogue;
  only propext, Classical.choice and Quot.sound occur. Reused the successful
  6 October full build at unchanged proof snapshot a88a66b. No proof source,
  dependency, experiment or certificate was changed.
- Metadata passes the official v0.4 JSON Schema pinned at upstream
  99c678e569c7c4c0772db297c5ddd5e4c9b6322e. Cross-checks confirm source locations,
  hashes, introduced-commit ancestry, toolchain and frozen-release coverage.
  The v0.1.0 DOI covers fourteen selected declarations; the two 6 October
  RootStream declarations are excluded. Validation details are in
  results/2026-10-07-publication-validation.json.
- Palomar remains not submitted. Comparator Challenge/Solution/configuration,
  module-system migration and independent-kernel verification are still pending;
  the current YAML files do not imply registry certification or peer review.
- Classification: verification/infrastructure progress and dissemination. No new
  mathematical result or conjecture resolution. Maintain the catalogue at meaningful
  formal milestones; next substantive work remains the original odd-shift terminal
  rows, with the parent-window-to-moments bridge as the next formal step.

## 2026-10-07 (Wednesday, Australia/Sydney): independent root-moment comparison

- User requested the next Palomar preparation step. Read current primary
  submission policy and template, repository sources, roadmap and prior records;
  clean main at f5e3572 fetched/FF-only current. This is publication preparation,
  not the scheduled computational research task or a new conjecture result.
- Stated the exact boundary before implementation: independently expose and
  prove uniform root enumeration, odd-coefficient/filter identities and the
  forced-factor consequence of H moments. Parent-window moment derivation,
  iteration and the all-degree bound remain outside the advertised statement.
- Challenge.lean is 54 lines/2,591 bytes, imports only Mathlib and gives the
  coefficients and geometric sum explicitly. Solution.lean has the same theorem
  type and combines existing proofs without importing Challenge. The deliberate
  Challenge placeholder is separate from the proved development. No new axiom,
  assumed target, native_decide or proof bypass occurs in the Solution closure.
- Current Palomar requires at least Lean v4.35.0-rc2, confirmed against its
  toolchains.json. Upgraded the root pin and committed dependency manifest to
  matching Mathlib 065356127b1dc0016f66b7283ce0ce2c4055aa55. All twenty project
  Lean sources now use modules and public interfaces; definition bodies needed
  by clients are exposed. Certificate export preserves its numerical data.
- Compatibility repair: the old scalar-normalisation example no longer reduces
  through the newer field inverse; explicit inverse cancellation proves the
  same statement. Updated deprecated imports/lemma names. The initial old-pin
  module check and two upgrade build attempts failed before these repairs;
  successful final evidence is retained separately, without a success claim for
  those attempts. Cache retrieval was limited to the needed dependency closure.
- Full lake build passes 2,572 jobs in 27.153959s. Sixteen catalogue declarations
  and the new combined package pass type/axiom queries (13.180482s/13.484967s).
  Ninety-six distinct reported proof declarations use only standard axioms.
  The sole final warning is the deliberate Challenge sorry. Metadata schema,
  source/header/size/statement checks and saved-certificate regeneration pass.
- Added comparator.json, a sandboxed Linux verification script and a manually
  dispatched GitHub Actions workflow requesting Lean, NanoDa and con-ron.
  Local macOS lacks Linux/bubblewrap; actual Comparator and independent-kernel
  results remain pending this workflow. No sandbox bypass is used. Current
  formalization metadata records this status, and PALOMAR.md explains the exact
  theorem and submission boundary. No Palomar intake or registration yet.
- Classification: verification/infrastructure progress. No new mathematical
  result or first-formalisation claim. The original nine catalogue groups retain
  their immutable historical audit; Zenodo v0.1.0 excludes this package. Research
  priorities remain the original terminal rows and parent-window moment bridge.


### Linux comparison completed

- Manually dispatched run 37551138645 passed at immutable source
  15ca311e989d36ead9f7eaa99bc8537a2e41ae78. Source checks, Linux full build and
  bubblewrap sandbox setup passed; the comparison step ran for 34 seconds.
- Actual log confirms con-ron accepted the exported proof, NanoDa accepted it,
  Lean's default kernel accepted it, and Comparator reported the solution okay.
  No sandbox bypass or extra submitted configuration keys. This verifies the
  combined package and its dependencies, not separate comparison of all sixteen
  historical catalogue declarations. Retained comparison output and updated
  validation record identify the run, job, timestamps and exact source hashes.
- Added the combined package as the tenth catalogue group (seventeen selected
  declarations across both snapshots), retaining the original nine groups'
  source pins and archive coverage. Updated public metadata and readable guides
  with actual verification success. This completion changes documentation only;
  all Lean sources, dependency pins and verification scripts still byte-match
  the checked commit. Palomar intake and registration remain unperformed.
- Classification remains verification/infrastructure progress. No novelty,
  firstness, all-degree bound or characteristic-two conclusion follows.

## 2026-10-07 (Wednesday, Australia/Sydney): prior-formalisation search

- User requested a focused priority search after setting a first-proof or
  first-formalisation publication criterion. Clean main at 8994e608 fetched
  and remained current by fast-forward-only update; origin verified.
- Searched public GitHub code/repositories, Palomar's direct API, indexed
  community/Zulip and archive pages; inspected the source paper, pinned Mathlib
  and plausible matches. The apparent formal-database predecessor is LaTeX
  paper text, not Lean. Other inspected hits concern real-number conjecture
  statements, unrelated 2-adic results, Python tilings or generic libraries.
- No earlier public Lean version of the specific root/coefficient/forced-factor
  package found. General Vandermonde moment rigidity already exists in Mathlib;
  this project cannot claim its first formalisation. Underlying mathematics is
  in Lai–Sprang Section 3, so it is not a first proof.
- Retained scoped findings, primary links and API evidence in
  results/2026-10-07-prior-formalisation-search.{md,json}, including transient
  rate limits, successful retries and indexing/coverage limits. No priority
  claim, external contact or Palomar submission. Submission remains on hold;
  full Proposition 2.3 would be a stronger formal milestone.
- Classification: literature/provenance verification; no mathematical increment.
  No proof, dependency or experiment changed. Validate records and the complete
  documentation diff; a repeated Lean build would not test these changes.

## 2026-10-08 (Thursday, Australia/Sydney): finite parity windows to moments

- Clean main at caa12a7 fetched and fast-forward-only current; expected origin,
  no active run lock/process. Read current sources, roadmap, prior records and
  primary Lai–Sprang Section 3. Stated the finite-window/moment question before
  coding; retained odd main-theorem versus auxiliary-bound distinction.
- Proved filter composition, support-aware cross-convolution, finite-window
  moment extraction and four parity-budget inequalities in WindowMoments.lean.
  Combined with existing root enumeration and forced-factor proofs for the
  named support stream. Root moments are now conclusions from parity windows;
  neither zero quotients nor shift zero are excluded.
- Full pinned Lean build and separate declaration/axiom audit passed; six new
  reports use only standard axioms. Existing Challenge placeholder is isolated;
  no new proof placeholder or bypass. Detailed timings/evidence in the dated
  validation/build/audit records. No Python changes/tests, finite search,
  certificate exports, dependency update or Comparator rerun.
- Classification: verification/infrastructure progress, no new mathematical
  theorem or priority claim. Does not prove parent-row extraction, child degree
  bookkeeping, iterated cutoff, auxiliary all-degree bound or a binary result.
- Next formal step: polynomial parity split plus actual finite parent-window
  extraction/support bounds; next computation: original odd-shift terminal
  rows with nonzero C and coprime quotient. The terminal obstruction remains.
- Proof snapshot: 931160ccf298f9d69c65f76d60e810b7a382ae24. Added the
  new group to the catalogue with exact types, source hashes and that immutable
  pin; all ten prior groups are unchanged. Official v0.4 metadata schema and
  new-group provenance checks passed. This group is outside the previous
  Comparator and Zenodo snapshots; publication/submission status is unchanged.

## 2026-10-09 (Friday, Australia/Sydney): all-shift low-degree terminal exclusion

- Clean main at f61dac5 fetched and fast-forward-only current; expected origin,
  no prior run lock or active research process. Read current source, recent
  ordinary/formal results and automation memory before selecting work.
- Asked whether the actual terminal rows exclude low-degree quotients at all
  shifts. Proved that F=1+...+t^(N-1) has no N-row zero window for r>=2:
  an explicit adjacent difference is nonzero, using either a supported odd
  index or the exceptional shift's valuation-one pair.
- The terminal norm W=V0^2-t V1^2 preserves both degree and order of V.
  Below H=N/2 its residue congruence forces a monomial, which the original
  rows exclude. Even shifts already force a factor too large for this degree.
  Thus every terminal quotient has degree at least H. Combined with the
  existing exact-degree descent, j-d<=N now holds for every shift whenever
  d<N(3N/2-1), improving N(N-1). No endpoint assumption is needed in this proof.
- At e=H over F_5, V=1+t+3t^2,M=1 satisfies the norm congruence with C=2
  but has first stream row 2. Retained this boundary control and genuine r=1
  failure; neither is misrepresented as a new counterexample for r>=2.
- Exact polynomial product controls and independently expanded root-sum row
  obstructions passed, including shift zero and indices beyond 2^54. Saved
  input ranges, endpoints, outputs and runtime in the dated check JSON;
  Python 3.9.6, standard library, no randomness. Existing Python regressions
  passed. No optimiser, expanded box, certificate export, Lean source/build
  or dependency change. Full proof and evidence boundaries are in
  results/2026-10-09-terminal-low-degree.md and the dated validation record.
- Refreshed primary Lai–Sprang v1 and BPZ v1 versions and ANL quadratic/
  unbounded-deficiency exclusions. Scoped searches found no relevant later
  resolution; indexing and one Garrett–Robertson content-fetch timeout limit
  absence claims. No binary candidate proposed or retired stream expanded.
- Classification: mathematical progress on the auxiliary bound, by ordinary
  proof. Not an all-degree theorem, Lean result, new odd-characteristic
  main counterexample, characteristic-two advance or established novelty.
  Next informative question: degree-H norm solutions and their original parity
  rows. Next Lean step remains parent-row extraction and degree bookkeeping.

## 2026-10-10 (Saturday, Australia/Sydney): actual parent windows to forced factors

- Clean main at 8460e29 fetched and fast-forward-only current, expected origin,
  no prior run lock or active research process. Read automation memory, current
  sources, recent ordinary/formal records and primary parity argument.
- Asked before coding whether the actual parent window supplies the parity
  rows and exact degree budgets. ParentWindow.lean proves the canonical split,
  both filter identities, all four degree/shift row counts, coefficient-based
  degree bounds, and geometric quotient degree/expansion identities.
- Composed these with the existing named-stream theorem: a factored parent
  with the specified zero window forces the next binomial factor in both
  canonical children. No assumed parity rows, quotient degree budgets,
  enumeration, or moment vanishing remains. Shift zero, zero components and
  the original r=1 comparison are included without endpoint assumptions.
- Classification: verification/infrastructure progress on the ordinary proof,
  not a new mathematical result. Still needed: odd-subsequence cancellation,
  nonzero leading-child selection/shift, next factor identity and iteration;
  the stronger terminal cutoff and all-degree bound are not Lean theorems.
- Full pinned build and separate type/axiom audit are retained in the dated
  validation records. No new placeholder, axiom or proof bypass; the pre-existing
  isolated Challenge statement placeholder is outside this proof closure.
  No dependency update, Python change, finite search or retired-stream expansion.
- Primary LS v1 and BPZ v1 pages and ANL v2 quadratic/window exclusions were
  refreshed. No comprehensive new frontier or novelty search was claimed.
  Next computational question remains degree-H terminal norms and original rows.
  See results/2026-10-10-parent-window.md for exact hypotheses and limitations.
- Proof snapshot: 75e5c61870de95e901f99b5a48e74a55919f87d7. The catalogue
  adds the exact parent-window declarations and hypotheses with immutable source
  hashes; all eleven historical groups remain unchanged. The pinned v0.4 metadata
  schema and new-group provenance checks passed. No new archive or submission.

## 2026-10-11 (Sunday, Australia/Sydney): all-shift degree-H boundary cover

- Clean main at 51f72c0 fetched and remained current by fast-forward-only update;
  expected origin, no prior run lock or competing research process. Read current
  ordinary/formal sources, roadmap, research and automation records before work.
- Asked whether the first unresolved terminal quotient degree H=N/2 can be
  excluded at every shift. Norm reduction gives two sparse shapes but does not
  exclude actual windows. Stated the alternative complete shift-cover question
  before implementing it; no expanded multiplier or shift search was substituted.
- Ordinary covering proof: D=N-1+H and D+1 rows use an interval of length 2D+1.
  Choose dyadic L>2D+1 and split M modulo NL. Every coefficient except at
  most one is fixed; the remaining coefficient is in {0,H,-H}. All original
  shifts, however large, are included in this finite overapproximation.
- At p=5,13,41,17 every abstract row matrix has full column rank, certified
  by a saved nonzero square minor. Independent original-root-sum/Bareiss
  readback checks all 3456 cases and complete coverage. This proves all-shift
  exclusion at degree H for these fields. Combined with the existing ordinary
  descent and lower-degree exclusion, strict cutoffs rise to 24,24,96,384.
- Classification: mathematical progress on the auxiliary bound by ordinary
  argument plus exact finite proof. No all-degree resolution, uniform-prime
  boundary result, characteristic-two advance, Lean theorem or novelty claim.
  Initial exploratory rank checks were followed by independent certificates;
  rank diagnostics alone are not used as proof evidence.
- Reproduced the 5/9 October small controls, preserving r=1; 45 Python tests
  pass, including readback with generation/elimination disabled, corruption,
  Bareiss and inclusive/large-shift controls. Existing pinned lake build passes;
  its isolated Challenge placeholder is unchanged and outside completed proofs.
  No Lean source, dependency, catalogue, archive or publication action changed.
- Weekly assessment distinguishes Monday/Friday/Sunday auxiliary mathematics,
  Tuesday/Thursday/Saturday verification, and Wednesday provenance work. Added
  a supersession note to the dated 2 October compatibility discussion and removed
  the stale current TODO to re-prove the completed parent-to-moment bridge.
- Refreshed LS v1 Proposition 2.3/Section 3, BPZ v1, ANL v2 Section 7.2 and
  Garrett–Robertson v2 Section 5. One anchored fetch failed before full HTML
  succeeded. Scoped searches found no later binary resolution, without an
  absence claim; rational/quadratic and unbounded-window exclusions retained.
- Next informative experiment: seek a symbolic row obstruction or controlled
  common divisors of minors, uniform in N and the prime. Do not default to
  extending fields/degrees: the present integer minors have odd factors.
  Next Lean lemma: odd-subsequence cancellation and exact leading-child degree
  and shift, then the geometric identity and iteration to the existing cutoff.
- Complete proof, ranges, commands, timing, certificates and validation are in
  results/2026-10-11-sunday-integration.md and the dated JSON records.

## 2026-10-12 (Monday, Australia/Sydney): prime-independent boundary obstruction

- Clean main at aca9047 fetched and remained current with fast-forward-only
  update; expected origin, no competing run lock/process. Read recent ordinary
  proofs, source, research/automation records and primary literature first.
- Asked before coding whether normalized integer terminal matrices have
  maximal minors with power-of-two common divisor. Kept exactly the existing
  N=4,8,16 boundary covers and quotient degree H; no added primes/degrees.
- Exact selected-minor gcds are powers of two for N=8,16. At N=4 three
  cases instead have gcd 3. An actual no-hole matrix at M=4 has kernel
  (1,2,2) modulo 3 and gcd 3 over all its maximal minors. Thus the stronger
  all-odd-characteristics rank hypothesis is false; this is not a spurious
  abstract coefficient, but characteristic 3 is inadmissible for N=4.
- The common-divisor lemma proves full rank for every admissible prime at
  these three scales. Together with existing descent/low-degree exclusion,
  the all-shift cutoffs d<24,96,384 now hold for ALL primes with r=2,3,4,
  respectively. Yesterday's four-prime limitation is removed. Uniform N,
  the all-degree N-bound, its N-or-2N branch and characteristic two remain open.
- Independent readback expands the integer formal series and recomputes all
  4362 saved determinants over Fractions, without support-formula generation,
  modular elimination or Bareiss code. Complete-cover and gcd checks pass;
  the 50-test regression suite includes nine corruptions, root-sum readback,
  exact modulo-3 failure and existing r=1 controls. Generation 1.866 seconds,
  readback 3.299 seconds; Python 3.9.6, standard library, seed null. Reproduction
  and full proof are in results/2026-10-12-prime-obstruction.md; exact inputs,
  selected minors and validation are retained in the accompanying JSON files.
- Classification: mathematical progress via ordinary argument and exact finite
  proof, not finite agreement, a Lean theorem or established novelty. No Lean
  source/build, dependency, catalogue, release or retired-stream expansion.
- Refreshed LS v1, BPZ v1, ANL v2 quadratic exclusion and Garrett–Robertson v2
  unbounded-window discussion. Scoped searches found no later relevant binary
  resolution, with indexing/noise limits; no binary candidate was proposed.
- Next substantive question: dyadic original-row identities forcing odd gcd
  divisors to be incompatible with v_2(p-1)=log_2 N, uniformly in N. Preserve
  the modulo-3 control; do not substitute routine higher-scale certificates.
  No such uniform identity was obtained. Next Lean step remains cancellation,
  exact leading-child degree/shift and geometric-factor iteration.

## 2026-10-13 (Tuesday, Australia/Sydney): formal descent reaches the cutoff

- Clean main at 424e579, expected origin; fetch/fast-forward-only remained
  current. No competing run found. Read migrated memory and actual sources;
  the scheduler's first-run label did not erase prior work or require a new
  foundation. Lean and advertised research files are present.
- Stated the exact surplus-2s to surplus-s question before coding, including
  nonzero child, exact floor-half degree and shift n+epsilon*delta. Completed
  odd-subsequence cancellation and the next geometric identity, composed with
  the existing parent-window forced-factor theorem, then iterated the step.
- DescentStep.lean proves any nonzero R with d+N zero rows has d>=N(N-1),
  uniformly in every shift and admissible prime. Its contrapositive gives
  a nonzero coefficient among 1,...,d+N for d<N(N-1). No endpoint assumption,
  terminal nonvanishing assertion or target bound is assumed. Includes N=2;
  the genuine r=1,d=2 comparison remains outside its strict cutoff d<2.
- Classification: verification/infrastructure progress on the 2 October
  ordinary proof. No stronger mathematical cutoff, all-degree conclusion,
  terminal dichotomy proof, characteristic-two construction or novelty claim.
  The terminal witness is not packaged by this degree-inequality induction.
- Full pinned lake build passed in 6.738s; separate seven-declaration type/axiom
  audit passed in 2.221s. Only propext, Classical.choice and Quot.sound. No
  new sorry, axiom, native_decide or dependency change; existing isolated
  Challenge placeholder remains outside this closure. No Python code/search
  or retired-stream expansion. Results and exact commands are retained in
  results/2026-10-13-{descent-cutoff.md,validation.json,descent-audit.txt,lean-build.txt}.
- Refreshed LS v1 and BPZ v1 primary pages; scoped arXiv searches found no
  later characteristic-two resolution, without an absence claim. Reopened
  ANL v2/GR v2 baseline exclusions; ANL quadratic-text find failed, so prior
  attribution is retained rather than newly asserted. No binary candidate.
- Next computation remains the uniform-N original-row/prime obstruction.
  Next formal target is the 9 October low-degree terminal exclusion enabling
  d<N(3N/2-1). Do not repeat the completed descent, generic bridges or attainment.
- Proof snapshot a29effc281ad4d0f16a78b14f52ea0b0bf6a6ea1; catalogue updated with exact declarations,
  immutable source hash and passed schema/provenance validation. All twelve earlier
  groups retain their evidence. No archive, Comparator rerun or registry submission.

## 2026-10-14 (Wednesday, Australia/Sydney): uniform dyadic-gap localization

- Clean main at 137f705, expected origin, fetch/fast-forward-only already
  current; no competing research lock. Read migrated memory, recent records,
  roadmap and actual support, cover, determinant and stream sources.
- Asked before coding whether original adjacent-row differences provide a
  uniform minor controlling odd prime divisors at the degree-H boundary.
  In each open N-block their last supported position is qN+u, where u is
  the capped 2-adic divisor of the even member of {q,q+1}.
- Ordinary proof: if e+u<N, a consecutive difference-row minor is triangular
  after column reversal, with diagonal +/-1 or +/-2. All row budgets are
  explicit. Therefore every odd characteristic has full rank; maximal-minor
  gcds divide a power of two. This is uniform in N, not inferred from tests.
- At e=H, remaining terminal windows require floor((M+H)/N)=0 or -1 mod H,
  of density 4/N. The theorem also gives a characteristic-independent proof
  for all e<H and excludes some larger quotient degrees at specified shifts.
  It does not improve the current all-shift cutoffs. No all-degree, binary,
  Lean or publication-novelty claim. Classification: mathematical progress.
- The actual N=8,e=4,M=21 stream has no minor of the single-gap triangular
  form, although its first five original rows have determinant 12 (nonzero
  mod 41). This exposes the method's limit at an odd exceptional shift; it is
  not a terminal counterexample.
- Constructive minors in the existing N=4,8,16 covers were independently
  checked from formal-series coefficients, original rows and Fraction
  determinants; no larger cover or prime search. General-degree identity
  endpoints and huge shifts use exact controls and original root sums.
  A scratch control-array endpoint error raised IndexError and was fixed
  before the successful rerun. Checker: 1.109s; Python 3.14.4, standard library,
  seed null. All 54 regression tests pass in 6.809s, retaining r1 and N4/mod3.
  No Lean source/build, dependency, catalogue or release changes.
- Proof and reproduction: results/2026-10-14-dyadic-gap.md; exact finite inputs
  and outcomes in dated gap-check/validation JSON. Primary LSv1, BPZv1,
  ANLv2 quadratic exclusion and GRv2 unbounded-window discussion refreshed.
  Scoped search found no later relevant binary resolution; no absence or
  novelty claim and no new/retired binary search.
- Next: symbolic multi-pivot elimination on the exceptional **odd** shifts,
  retaining adjacent dyadic tails and boundary coefficients. Do not repeat a
  larger cover. The next formal low-degree terminal exclusion can use today's
  direct gap proof instead of norm rigidity if that reduces the proof work.

## 2026-10-15 (Thursday, Australia/Sydney): formal low-degree terminal cutoff

- Clean main at 8947904, expected origin, fetch/fast-forward-only current;
  no competing run. Read memory, roadmap, recent results and actual sources.
- Stated before coding: prove original-row terminal nonvanishing for deg V<N/2
  from support gaps, enabling the stronger formal cutoff. A conditional gap
  lemma alone would not establish that target. Chose the direct 14 October
  route rather than additionally formalising 9 October norm rigidity.
- TerminalGap.lean proves actual support representation, upper-half block gaps,
  nonzero difference offsets one/two, available pivots, trailing/leading
  coefficient isolation and original-row telescoping. Terminal exclusion
  holds for every odd prime without N dividing p-1. Exact row budget includes
  both rows of each adjacent difference, all shifts and arbitrary V(0).
- Composed the proved terminal base with existing descent: under p-1=N(2k+1),
  N=2^(r+2), every nonzero degree-d multiplier has a nonzero row by d+N when
  d<N(3N/2-1). Lean r here is valuation minus two. This completes the planned
  formal target; no assumed terminal theorem, norm congruence or finite oracle.
- Classification: verification/infrastructure progress on existing mathematics.
  No stronger mathematical cutoff, all-degree result, binary advance or novelty
  claim. Boundary cutoffs 24/96/384 and exact shift localization remain outside
  this formal theorem; the original r=1 comparison is retained unchanged.
- Pinned full lake build passed in 7.796s and separate ten-declaration audit in
  7.146s, using only propext/Classical.choice/Quot.sound. No new sorry, axiom,
  native_decide or dependency change; existing Challenge placeholder is outside
  the proof closures. No Python algorithm/search changes or repeated suite.
  Reused mathlib polynomial trailing degree/finite-set maxima after source and
  Apache-2.0 licence inspection. Development API/arithmetic errors were repaired.
- LSv1/BPZv1 primary pages refreshed, plus ANLv2 quadratic exclusion and GRv2
  unbounded windows. Scoped search found no later relevant binary resolution,
  not an absence proof; no candidate or retired-stream search was started.
- Report: results/2026-10-15-terminal-gap.md; exact audited types, build and
  runtime metadata retained. Next computation: exceptional odd-shift boundary
  elimination. Next formal work should support that step; do not duplicate
  the alternative norm proof, completed cutoff or generic bridges.
- Proof snapshot ad99eeae946f1a948e6a49a69b1b92a75262459e; catalogue updated with exact declarations,
  immutable source hash and passed schema/provenance validation. All thirteen earlier
  groups retain their evidence. No archive, Comparator rerun or registry submission.


## 2026-10-16 (Friday, Australia/Sydney): two-residue boundary localization

- Clean main at 4bc942d, expected origin, fetch/FF-only current; no competing
  run or lock. Read memory, roadmap, recent proofs and actual row/cover sources.
- Stated before coding: can multiple difference rows uniformly exclude the
  exceptional odd boundary strips, without enlarging complete covers? Exact
  unit-pivot exploration on the existing scales suggested a difference-only
  obstruction; seven prescribed offset traces at N=8,16,32 helped inspect it.
- Proved uniformly for every dyadic N>=8 and odd characteristic: an odd
  degree-H terminal failure requires M=1-N or 1-H modulo NH. These two
  classes have density 4/N^2 among all shifts. No admissible-prime condition
  is needed for this odd-shift lemma; the earlier even-shift argument retains it.
- Three explicit mechanisms: antiperiodicity forces a sparse degree-H divisor
  of x^N+1, contradicted by its reflection product's x^6 coefficient +/-2;
  two E rows force the leading coefficient to vanish; a next-block gap supplies
  an invertible triangular minor. All row budgets and boundary values retained.
- Classification: mathematical progress by ordinary proof. No new all-shift
  cutoff, all-degree bound, characteristic-two construction, Lean theorem or
  novelty claim. The two remaining offsets lack two needed rows; those cannot
  be silently assumed. N=4/modulo-3 and genuine r=1 controls remain unchanged.
- New narrow checker independently reads formal-series original rows at only
  the existing N=8,16 complete abstract covers; verifies the proof identities,
  reflection coefficient and triangular minor. No expanded complete cover or
  multiplier search. Python 3.14.4, standard library, seed null; dated JSON
  retains checker runtime. All 57 tests passed in 7.253s, including negative and
  endpoint controls plus existing root-sum/certificate/control regressions.
- An invalid initial scratch relative-module invocation was corrected before
  the probe ran. No Lean/dependency/catalogue/release changes or Lean build.
- LS2606.00633v1 and BPZ2608.22078v1 remain listed; ANL1806.04478v2 quadratic
  exclusion and GR2405.14454v2 unbounded windows refreshed. Scoped primary
  search found no later relevant characteristic-two resolution, not absence or
  novelty proof. No new binary candidate or expansion of retired baselines.
- Full proof: results/2026-10-16-two-strip-localization.md; reproduction and
  validation accompany it. Next computation: combine original A with available
  D/E at the two residual offsets. Focused formal target: sparse divisor
  obstruction and, if needed, its antiperiodic convolution bridge.


## 2026-10-17 (Saturday, Australia/Sydney): formal sparse-divisor obstruction

- Clean main at a1ec371, expected origin, fetch/FF-only already current;
  no competing lock. Read memory, roadmap, recent proofs and actual Lean/row sources.
- Stated before coding: verify the uniform sparse-divisor obstruction from the
  16 October first strip, or expose a missing characteristic restriction.
  Completed SparseDivisor.sparse_not_dvd for all dyadic H>=4, arbitrary a,
  sigma^2=1, over every field with 2!=0. The explicit sum, degree, reflection
  identity and nonzero x^6 coefficient are derived, not assumed.
- Classification: verification/infrastructure progress on Friday's ordinary
  mathematics. Enables the algebraic step of first-strip exclusion, but the
  actual-row antiperiodic convolution bridge is not formalised. No new bound,
  all-degree result, characteristic-two construction or priority claim.
- Full pinned build passed in 12.174s; seven-declaration type/axiom audit in
  6.961s, standard axioms only. No sorry/added axiom/native_decide, dependency
  change, independent-kernel replay, Python change or finite search. Read
  mathlib polynomial/coprimality source and Apache-2.0 licence. Repaired
  development rewrite/simplification errors; no failed mathematical hypothesis.
- Rechecked LSv1/BPZv1 and ANLv2 quadratic/GRv2 window boundaries; scoped search
  found no later relevant binary resolution, not proof of absence. No retired
  examples expanded; N=4/mod3 and genuine r=1 controls remain unchanged.
- Report: results/2026-10-17-sparse-divisor.md, build/audit/runtime evidence.
  Next substantive step: original A plus available D/E at the two residual
  shifts. Prioritise a new boundary lemma over formalising all bookkeeping.
- Proof snapshot 417116c79e25edefcc9ecb9b1bcc9edaca1b1f84; catalogue exact types, immutable source
  hash and schema/provenance validation passed; all 14 earlier groups unchanged.
  No archive or registry submission.

## 2026-10-17 (Saturday, Australia/Sydney): the auxiliary N-bound is false

- Clean main at 0d95468. Interactive session with an explicit large budget;
  the user authorised committing directly to main. Read the descent,
  terminal, lift, low-degree and prime-obstruction records first.
- Question before coding: scan the terminal problem at all degrees for a
  shift at once. A terminal window FV at shift M is exactly a partial
  quotient of degree N+1 in <t^M F Lambda>. Lai–Sprang Proposition 2.3 caps
  partial quotients at N+1, so Delta_p=2N iff one occurs.
- A C Euclid scan found p=5 witnesses within seconds. The least, over all
  shifts by a complete dyadic cover, has deg V=8 at M=311. Its lift
  R=S(t^4), m=1244 has degree 44 and exact index 52: defect 8=2N.
  Root-sum readback confirms it. Lean's Sharpness.lean kernel-checks both
  certificates and the polynomial product 2^-8<2^-4 (standard axioms).
- Witnesses also at p=13 (deg V 76), 29 (326), 37 (1134), 53 (1128), each
  least over all shifts and each lifting to defect exactly 8. Hence Delta_p=2N
  and Lai–Sprang Theorem 1.2 is sharp for these characteristics, for every
  irreducible P by composition. The p=5 matrix has maximal-minor gcd exactly 5,
  so these are characteristic-specific, not integer rank drops.
- No witness with deg V<=250 for the other 46 primes p congruent to 5 mod 8
  below 1200; none <=2000 for p=61; none <=250 for N=8 primes 41,73,89,137
  and N=16 primes 17,113. A random model predicts least degrees near p^(N/2),
  so these empty ranges are not evidence for N, especially for N>=8.
- Two scanners (Python Berlekamp–Massey profile, C Euclid) agree exactly on
  p=5 and p=13 hit lists; p=5 also by direct nullspaces of every cover matrix.
  Mutation, r=1 and profile-versus-nullspace controls are in the new tests.
- Literature: Lai–Sprang v1 has no optimality discussion. Garrett–Robertson
  Conjecture 1.8 prints exponent 2^n, which conflicts with Adiceam–Nesharim–
  Lunnon's F_3 deficiency 4. Their level-two F_5 series also reaches
  deficiency 8 (explicit witness, checked against their morphism).
- Classification: mathematical progress (refutation plus branch selection),
  with one new Lean theorem. Open: p=61, every N>=8 prime, a uniform
  reason for 2N, characteristic two. Details and reproduction are in
  results/2026-10-17-lai-sprang-sharpness.md.

## 2026-10-18 (Sunday, Australia/Sydney): p=61 and a formal reverse lift

- Continuation of the 17 October session, after pushing a4e400f/e0afc2e on
  top of the 13–17 October automation commits (no conflicting claims: their
  degree-H boundary results are consistent with the p=5 threshold 44).
- A raksasa C cover for p=61 to deg V<=4000 (96,832 cases) has least hit
  deg V=2083, realized at M=22815 (an unrealizable case shares that degree).
  Root-sum readback: lifted degree 8344, shift 91260, index 8352, defect 8=2N.
  Every N=4 prime up to 61 attains 2N; the p=61 least degree is 8344.
- ReverseLift.lean proves the reverse lift generically (any stream with
  a(2n)=a(n); vanishing odd rows double the shift and the exact index) and
  reduces the odd-row condition for the named stream to residues modulo N via
  periodicity. The p=13 refutation follows from an 81-row kernel certificate,
  without evaluating the 323-row lifted one (`sharp13_refutes_N_bound`).
- FastCertificate.lean: residue stream, list dot products and a soundness
  theorem; chunked row checks keep kernel memory bounded. The non-default
  SharpnessCertificates target kernel-checks p=29,37,53,61 (12-324 s each on
  raksasa, under 5.5 GB). All six refutations are now Lean theorems.
  The laptop was swapping heavily, so the big checks ran on raksasa.
- Classification: one more prime (computational certificate, least degree)
  and verification progress (formal reverse lift; all six primes formal).
  N>=8 remains undecided.

## 2026-10-18 (Sunday, Australia/Sydney): integration after sharpness

- Clean main at 37f3007, expected solresol origin, fetch/fast-forward-only
  already current; no competing process or research lock. The separate
  17–18 October sharpness work was newer than automation memory and was read
  before choosing work. Owned lock created for this integration.
- Question stated before checks: do the p=5 all-shift exclusion below degree
  44 and actual degree-44 witness use compatible stream/row/endpoint semantics?
  Reproduced 304 cases at e<=7 with no event and 320 at e<=8 with two events;
  direct ranks with independently expanded integer-series coefficients agree.
  Original rational-definition expansion gives first index 52 at shift 1244,
  terminal value 4, endpoint 1340. Older cutoffs and r=1 remain consistent.
- Weekly mathematical outcome: the universal auxiliary N-bound is refuted;
  six N=4 primes attain 2N, with Lean proofs already committed. Today's result
  is VERIFICATION/INFRASTRUCTURE PROGRESS plus roadmap maintenance, no new
  theorem, new prime, N>=8 conclusion or characteristic-two advance.
- Corrected the heuristic inference: the cover has N(L+2T) abstract cases,
  supplying only an O(E^2) upper bound on (window,degree) pairs for fixed N.
  Independence, event probability and p^(N/2) waiting scale are not established.
  Updated the projected cell-only runtime arithmetic and retired obsolete
  active all-degree/boundary plans. No larger search or engine rewrite.
- Existing 11 sharpness tests, terminal lift/gap/two-strip checks and independent
  prime-obstruction readback passed; detailed commands and seconds in
  results/2026-10-18-sunday-validation.json. Default lake build passed in 26.581s;
  SharpnessAudit passed in 4.539s, 19 declarations with standard axioms only.
  No computational/Lean source, dependency or catalogue changes; no large
  certificate target rerun.
- Primary LSv1/BPZv1, ANLv2 quadratic and GRv2 unbounded-window sources refreshed.
  Scoped search found no later relevant characteristic-two resolution; no
  absence or priority claim. Rational/quadratic and retired-stream screens stay.
- Next bounded computation: try a parity-block recurrence for terminal rank
  defect with residual dimension bounded in N independently of e; verify against
  existing sharpness/boundary data and reject if residual states do not close.
  Next focused formal lemma: factor-implied odd-filter vanishing for a general
  reverse lift, using RootStream; this remains verification of known mathematics.

## 2026-10-19 (Monday, Australia/Sydney): a bounded boundary relation

- Clean main at 28afe09, expected solresol origin, no competing research lock
  or running search; fetched and fast-forwarded to 1eea18a before choosing work.
  Read automation memory, README/roadmap, recent results/log and actual support,
  original-root-sum, terminal-matrix, cover and solver sources. New remote wall
  tooling was preserved; no wall run or engine edit. Created an owned run lock.
- Question stated before coding: does parity splitting close the terminal rank
  problem on boundary data bounded in N, or does it lose essential kernel data?
  Proved an ordinary relation R in F_p^(2N) retaining root-exponential forcing
  and evaluations at all N-th roots. Two child relations merge using only 3N
  variables, independently of degree, including all nearly square row budgets.
- Proposition 2.3 of Lai–Sprang excludes invisible kernel vectors; it gives
  dim R=N+n-m and Lagrangian square states. A terminal event is exactly the
  fixed target (0,e_1). Exact degree, both endpoints and the next nonzero row
  follow from the existing F-multiple bound. Primitive-root moments alone fail
  on the known p=5 witness, whose full moment vector is [1,0,0,0].
- Classification: MATHEMATICAL PROGRESS (ordinary structural lemma towards the
  successor sharpness question). No new prime, reachable-state classification,
  characteristic-two result, Lean theorem or established publication novelty.
  The universal auxiliary N-bound was already refuted; it is not reopened.
- Bounded exact checks pass: 1,950 nearly square comparisons over p=3,5,13,41,17,
  independent original-root-sum relations, dimensions and square isotropy;
  actual representatives of the existing p=5,e=8 and p=41,e=4 covers. The
  72/216 abstract cases with no representative in the prescribed q range were
  explicitly skipped. Existing p=5 hits reproduced; no extra range searched.
  Independent affine solver reconstructs six selected states, including p=13;
  root-sum dot products and shift/next-row/moment negative controls pass.
- Commands: new identity run 5.978s; four focused tests 0.430s; eleven existing
  sharpness regressions 0.347s. Python 3.14.4, standard library, exact arithmetic,
  no randomness. No Lean/dependency changes or Lean build. Full reproduction,
  bounds, ordinary proofs and limitations in results/2026-10-19-boundary-relation.md
  and its check JSON. Complete diff reviewed before committing.
- Rechecked LS2606.00633v1, BPZ2608.22078v1, ANL1806.04478v2 quadratic exclusion
  and GR2405.14454v2 window discussion, with URLs and Sydney access date. Scoped
  primary searches found no later relevant characteristic-two resolution;
  no absence/priority claim, new binary candidate or retired-stream expansion.
- Next substantive step: derive a closed tuple of adjacent-offset/nearly-square
  relations with correlated binary transitions. Free pairing of independently
  reachable children is invalid; finite coordinate dimension alone does not
  establish feasible enumeration. Next focused formal target is the odd-block
  factorization/merge from existing named-stream identities; injectivity retains
  the explicit Proposition 2.3 dependency until that theorem is formalised.


## 2026-10-19 — user-requested stable toolchain upgrade

- Upgraded Lean 4.35.0-rc2 to stable 4.35.0 and mathlib from 06535612 to
  stable-release commit 56a005855ea17e0b0958f73ec801ae140b0a1679. Regenerated
  the manifest and synchronized current-version documentation. All 40 tracked
  Lean sources remain byte-identical; no compatibility proof repair was needed.
- Both clean main checkouts were fetched and fast-forward-only checked before
  work. The thesis sibling already used this stable pair and has no Littlewood
  dependency. Its default PhdThesisLean and non-default DiscreteMetricRegression
  targets passed unchanged at 77a93c5683c3a313ea62e303a4651acdab4fdf66.
- Default Littlewood build, all four large sharpness certificates (compiled
  sequentially), combined certificate target, all nine audit files, and all 80
  Python tests passed. The 73 distinct audited declarations use only standard
  axioms. The existing Challenge statement placeholder is outside those closures.
- The existing sandboxed Palomar comparison passed with Lean, NanoDa and con-ron
  on the stable toolchain. This acceptance covers the root-moment package only;
  no wider independent-kernel claim or submission is made. Historical catalogue
  snapshots, archive scope and original dated evidence remain unchanged.
- Report and full logs: results/2026-10-19-stable-upgrade.md and companion
  directory. Exact runtimes, resource measurements, source hashes and sibling
  validation are retained. Formalization metadata schema passed. No failed
  build, skipped test, new assumption, or new mathematical claim.
- Classification: dependency maintenance and verification/infrastructure progress.
  The substantive boundary-relation roadmap is unchanged.

## 2026-10-20 (Tuesday, Australia/Sydney): exact parity merge in Lean

- Clean main at 6ed71f1, expected solresol origin, no active research lock;
  fetched/fast-forwarded to 3238e07 before selecting work. The newly fetched
  computer-verified p=41/N=8 result was preserved, not rerun or called Lean-proved.
  Read memory, current roadmap, latest results and actual stream/matrix sources.
- Question stated before formalisation: can odd-block factorisation and both
  directions of the parent/child merge be proved with exact endpoint budgets?
  Proved all-root data for the named stream, root-squaring forcing/moment maps,
  the generic block merge, even/odd recurrences and natural-index parity
  equivalence. Empty and unequal blocks are included; r=1 remains covered.
- The Lean recurrence uses the raw stream a; the older Python relation uses
  c=a/H. Their forcing coordinates differ by H, with the same zero-forcing
  terminal targets. The normalization relation is explained, not claimed as a
  separate Lean theorem. No primitive-root-only compression is reintroduced.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS, formalising the algebraic
  part of the 19 October ordinary result. No new mathematical increment, prime
  decision, characteristic-two construction or novelty claim. Proposition 2.3
  is not assumed by the new theorems; its ordinary injectivity/dimension/terminal
  consequences remain outside this formalisation.
- Stable Lean/mathlib 4.35.0 pins unchanged. Default lake build passed 7.679s;
  dedicated audit passes with all 20 theorem closures standard-only and no new
  placeholder. Existing Challenge statement placeholder remains outside them.
  Four existing independent boundary regressions passed (0.401s command time).
  Final audit runtime, exact types, hashes, commands and logs are retained in
  results/2026-10-20-boundary-validation.json and the companion report/logs.
  No computational source, search range, dependency or large certificate changed.
- Primary LSv1/BPZv1 and ANLv2/GRv2 screens rechecked on 20 October; scoped
  characteristic-two arXiv queries found no later relevant resolution, without
  asserting absence. Retired quadratic/unbounded-window examples stay retired.
- Next substantive task: derive correlated adjacent-offset/size state closure
  or identify an obstruction. Do not freely pair reachable children. This
  algebraic bridge is complete; choose further formal work from new structural
  evidence rather than repeating bookkeeping or witness exports.


## 2026-10-21 (Wednesday, Australia/Sydney): correlated finite-state closure

- Clean main at 5fef89b, expected solresol origin, fetch/FF-only already
  current; no competing lock. Read memory, roadmap/recent results and actual
  stream, root-sum, boundary and Lean merge sources. Owned run lock created.
- Question stated before coding: can adjacent-shift/nearly-square relations
  close as a jointly realizable tuple under paired binary transitions?
  Proved closure with eight relations, q mod N and min(k,N). Explicit index
  formulas keep every child inside one input tuple, including q=0 and empty
  blocks. Induction from T(0,0) identifies every reachable state with an
  actual shift/size pair, eliminating independent-sibling false positives.
- Ordinary consequence: terminal sharpness events are binary-recognizable;
  existence is decidable for each fixed odd prime by finite reachability.
  No graph enumeration or uniform accepting path is supplied; the crude
  bound N(N+1)p^(32N^2) is not a practical complexity claim. Terminal meaning
  retains the 19 October Proposition 2.3 dependency. No Lean assumption added.
- Classification: MATHEMATICAL PROGRESS on the successor sharpness question.
  The auxiliary N-bound remains refuted. No new prime, characteristic-two
  result, numerical-wall automaticity theorem or established novelty claim.
- Reused the existing pure merge; bounded checks compare all tuple components
  to full original-root-sum matrices over p=3,5,13,41 at prescribed small
  parents and all four transitions. Existing p=5,p=13 and r=1 positive controls
  pass; shifted/phase/size controls pass. Independent affine reconstruction
  returns the known p=5 polynomial. No expanded witness or wall search.
- Python 3.14.4 standard library, exact arithmetic, no randomness. New check
  command 3.539s; 12 relevant new/existing tests pass in 1.124s. No Lean source,
  dependencies, catalogue or build changed. Complete proof, commands, ranges
  and limits in results/2026-10-21-correlated-state.md and companion JSON.
- Primary LSv1/BPZv1 and ANLv2/GRv2 screens refreshed21Oct. Scoped searches
  found no later relevant characteristic-two resolution, not proof of absence
  or priority. Retired binary examples remain retired.
- Next substantive question: state compression or uniform accepting digit
  paths; test proposed compression by conflicting continuations of existing
  full states. Next formal lemma: tuple index closure and word induction,
  retaining the terminal soundness dependency explicitly. No brute-force
  state enumeration warranted merely by the new finite bound.


## 2026-10-22 (Thursday, Australia/Sydney): correlated reachability in Lean

- Clean main cd124e6, expected origin, fetch/FF-only current; no competing lock.
  Read memory, current notes/log and actual stream/merge/tuple/oracle sources.
  Stated the exact paired-transition and word-realisation question before coding.
- Proved exact eight-relation closure, root-phase reduction, capped-size update,
  digit-word induction, leading-zero invariance and the converse binary encoding.
  Reachable states are exactly actual shift/size tuples. The finite-state type
  and infinite named-stream specialization are proved; r=1 is retained.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on the 21 October ordinary
  structural lemma. No new mathematical sharpness result, prime, characteristic-two
  construction or novelty claim. No target recurrence assumed. Proposition 2.3,
  terminal interpretation, effective graph enumeration and the sharper subspace
  cardinal bound remain outside Lean. Raw-stream/normalized-coordinate distinction
  retained. No independent-kernel replay or large-certificate rebuild.
- Stable Lean/mathlib pins unchanged. Default build passed 7.488s; all 15 new
  theorem/instance axiom closures standard-only, audit 2.429s. Existing Challenge
  statement placeholder lies outside those closures. Twelve focused boundary
  regressions passed in 1.262s command time. No Python algorithm or search change.
  Development elaboration/typeclass/rewrite issues repaired; no mathematical
  hypothesis failed. Complete diffs inspected. Detailed scope, commands, hashes
  and logs in results/2026-10-22-correlated-state-lean.md and companion files.
- Refreshed primary LS2606.00633v1/BPZ2608.22078v1/ANL1806.04478v2/GR2405.14454v2.
  Scoped arXiv search found no later relevant characteristic-two resolution;
  this is not absence/priority proof. No retired binary candidate was expanded.
- Next substantive task remains compression by conflicting continuations among
  already reached tuples, or uniform accepting digit words. Closure is complete;
  choose further formal work from new structural evidence instead of repeating it.


## 2026-10-23 (Friday, Australia/Sydney): obstruction to square-state compression

- Prepared runtime check passed without installs/downloads. Clean generated work
  branch b60cf9a, expected origin; fetched, checked ancestry, preserved work and
  created tracking main. Fast-forward-only merge current; no competing run.
- Stated square/phase/capped-size sufficiency question before implementation.
  Bounded exact F_5 collision test found T(31,4), T(63,4): same compressed
  state, but word (0,1),(0,0),(1,0) leads to rejection/acceptance. The next-shift
  square also agrees initially, and k agrees exactly. This disproves both
  proposed compressions; it does not prove all eight relations necessary.
- Classification: MATHEMATICAL PROGRESS, a finite verified obstruction to a
  meaningful structural reduction towards Delta_p=2N. No new prime, global
  sharpness theorem, characteristic-two construction, Lean or novelty claim.
- Fixed reproducer independently checks all components from original root sums,
  all target decisions via affine solving, accepting dot products and rejection
  duals. r=1 control retained. Twelve focused regressions pass (0.625s).
  Python 3.12.14 standard library, no randomness; discovery 33.802s, retained
  check under one second. Exact ranges, endpoints and commands in the report.
- Primary versions LSv1/BPZv1/ANLv2/GRv2 refreshed. Newly noticed Hofer
  2610.12691v1 explicitly retains characteristic two as the unresolved case.
  Scoped search is no absence/priority proof; retired candidates not expanded.
- Next: four-square bordered-relation reconstruction, treating singular blocks;
  test continuations only after deriving the hypothesis. No dependency or Lean
  source changes; Challenge placeholder remains outside evidence. Complete
  report and fixed check: results/2026-10-23-square-state-obstruction.md and JSON.


## 2026-10-24 (Saturday, Australia/Sydney): uniform terminal-certificate lift

- Read saved Start, bootstrap recovery, actual sources, roadmap and recent
  results. Prepared-runtime check passed before setup; no installation/download,
  dependency/pin changes or other repository work. Clean work at 61c0c33 matched
  fetched origin/main; preserved work and created tracking main, FF current.
- Stated the exact all-scale odd-row/terminal-product question before editing.
  TerminalLift.lean now derives geometric-factor odd-row annihilation at every
  intermediate scale, the all-row identity through scale N, exact-certificate
  transport and product 2^(-2N) from j=deg S+2. Both endpoints are transported;
  r=1, zero polynomial/row and arbitrary nonnegative shifts are included.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on the 5 October ordinary
  proof. No new mathematical sharpness result, prime decision, characteristic-two
  construction or priority claim. Terminal existence and boundary acceptance to
  exact certificate still need separate proofs; Proposition 2.3 is not assumed
  as an axiom or counted as formalised.
- Default Lean 4.35.0 build passed (6.006s); all nine new declarations audited
  with standard axioms only (4.003s). New source has no warning/sorry/added axiom/
  native_decide. Challenge's existing placeholder is outside the proof closure.
  Audit derives the r=1 product and checks omitted-factor/over-scale controls.
  Existing root-sum check: 2,885 fixed identities (0.013s); 11 sharpness tests
  passed (0.209s). No Python code or ranges changed, no witness search expanded.
- Weekly HUMAN literature findings were not available in the saved checkout;
  first review may not yet have run. Reused 23 October source record, with only
  targeted Lai–Sprang v1 functional-equation/hypothesis verification today.
  No fresh broad search, external-host access or schedule changes.
- Next substantive task remains singular-inclusive four-square reconstruction
  or uniform accepting paths. Reuse the completed lift; no repeated bridges or
  routine instance exports. Full statements, checks and limitations are in
  results/2026-10-24-terminal-lift.md and companion evidence files.

## 2026-10-27 (Tuesday, Australia/Sydney): coupled target preimages in Lean

- Scheduled 26 October 21:20 UTC is Tuesday 27 October 08:20 AEDT. First sourced
  prepared env.sh and passed check.py. Clean generated work at db79617 matched
  fetched solresol origin/main; preserved work and created tracking main, FF-only
  current. Read saved Start, bootstrap recovery, current TODO/log, actual source
  and the 24 October weekly literature handoff. No installation or pin change.
- Question stated before coding: derive the target's two primitive child tests
  from the existing merge and check the generic affine compatibility obstruction.
  TargetPreimage.lean proves both orientations, exact four-digit endpoints,
  actual infinite Hankel membership and the named-stream specialization, including
  empty blocks and r=1. Root data discharge nonzero/negation/squaring premises.
- Generic affine intersection is equivalent to the zero difference class modulo
  the sum of directions; representatives do not affect it. Uniqueness explicitly
  requires trivial direction intersection. Actual affine-slice packaging and
  cardinality/dimension results remain outside Lean, as do Proposition 2.3,
  no-invisible-vector, exact even-shift stripping and the exact-certificate bridge.
  Raw forcing retains alpha rather than assuming the normalized simplification.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on Monday's ordinary
  argument. No new mathematical sharpness decision, prime, uniform accepting word,
  characteristic-two construction, archive coverage or priority claim. The
  Challenge.lean:37 placeholder is outside all 12 audited proof closures.
- Default build 5.039s; 12-declaration standard-only axiom audit 4.039s;
  three focused tests 2.049s command time; unchanged 800 prescribed target
  comparisons 7.052s. Infinite-stream proofs, exact finite controls, no randomness,
  no expanded box or large-certificate rebuild. Lean/mathlib pins unchanged.
- Targeted Lai–Sprang v1 hypotheses read on 27 October; other source/access
  limitations remain in the weekly handoff. No broad daily search or new binary
  candidate. Exact statements, commands, development issues, hashes and limits:
  results/2026-10-27-target-preimage-lean.md and companion validation/logs.
- Next substantive question remains shared-prefix evolution of the compatibility
  class on actual p=5/p=13 accepting/rejecting paths. Do not substitute more generic
  packaging, repeated lift proofs or routine certificates for that investigation.


## 2026-10-30 (Friday, Australia/Sydney): full target-slice profiles do not close

- Scheduled 29 October 21:20 UTC is Friday 30 October 08:20 AEDT. Prepared
  runtime check passed without installs/downloads; exact pins/readiness retained.
  Clean work at 09cc7ab matched fetched solresol origin/main. Preserved work,
  created main and completed FF-only check. No overlap reported by parent.
- Read Start, bootstrap recovery, latest weekly human-literature handoff,
  README/TODO/log, actual relation/target/oracle sources and recent results.
  Stated compatibility-class transport question before coding. The bounded
  prescribed-prefix-plus-one-digit attempt finds T(62,8),T(126,8) over F_5.
- The two actual saturated states have equal full next-digit affine-slice
  profiles for all four digits, including homogeneous directions when the
  affine slices are empty, phase, exact k and current rejection. Shared digit
  (1,1) separates successor singleton slices. Thus no deterministic (even
  nonlinear) update closes this profile. This resolves the 28 October closure
  question at saturated size; the earlier fixed-affine-locus obstruction is
  separate. No claim of terminal language inequivalence: 11 prescribed suffixes
  did not distinguish acceptance, and both displayed successor targets reject.
- Classification: MATHEMATICAL PROGRESS on auxiliary sharpness structure,
  a finite exact obstruction to a meaningful compression. No new prime,
  uniform acceptance, characteristic-two result, Lean theorem or priority claim.
- Independent original-root-sum readback certifies 20 local systems and both
  current rejections by explicit primal/dual identities. Verification performs
  no elimination or relation recursion; inclusive original endpoint 576.
  Four new tests plus existing boundary/target/four-square/affine controls:
  26 pass. r=1 and F_13 retained. Python 3.12.14 standard library, no randomness.
  Seven guarded commands pass in 10.304s; discovery only 52 F_5 / 37 F_13
  prescribed states, no boxes/graph/witness expansion. No Lean source changed
  and no new build/audit claimed. Existing Challenge placeholder unused.
- Targeted Lai–Sprang v1 theorem/functional-equation/Proposition 2.3 reading
  accessed 30 October; other frontier/source limits inherited from the weekly
  handoff. No broad daily search or new binary candidate. Complete proof,
  reproducible commands, hashes and limits in results/2026-10-30-compatibility-profile-obstruction.md
  and companion certificate/validation/logs. Full diff inspected before commit.
- Next identify transverse forcing/output response lost by empty target slices
  using this fixed collision. Do not repeat affine packaging or expand witnesses.
  Feasible-only reductions, uniform Delta_p=2N and characteristic two remain open.


## 2026-10-31 (Saturday, Australia/Sydney): even-shift stripping in Lean

- Scheduled 30 October 21:20 UTC = 31 October 08:20 AEDT. Environment startup
  completed with the verified source-version binding; sourced saved env.sh and
  passed check.py before work and after fetch. Clean generated work at fb16a73
  matched fetched solresol origin/main. Preserved work, created main and checked
  FF-only current. Read saved Start, bootstrap recovery, latest weekly handoff,
  README/TODO/log, 30 October obstruction and actual relevant foundations.
- Stated exact even-shift reduction question before coding. EvenShift.lean proves
  geometric parity-factor propagation from degree+1 terminal rows, A(2m,2n)
  iff A(m,n), odd-size exclusion at even shift, shift-zero exclusion and an odd
  representative with the same dyadic factor in shift and size. Polynomial
  terminal existence is equivalent to actual boundary-target membership;
  normalization at 1 follows from proved nonvanishing. Includes empty sizes
  and the H=1/r=1 boundary. No assumed target, endpoint, rank or invisible lemma.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on the 26 October ordinary
  argument. This enables a checked reduction to odd-shift compatibility; no new
  sharpness decision, prime, uniform accepting word, characteristic-two result,
  priority, independent-kernel replay or archive coverage is claimed.
- Full build 6.004s; 15-theorem and two named-regression standard-only axiom audit
  4.004s; three focused tests 2.002s; unchanged 800 prescribed target comparisons
  7.005s. Guarded sequential runs, exact arithmetic, no randomness. New proof,
  audit and root module pass prohibited-token scans. Existing Challenge.lean:37
  placeholder is outside audited closures. Actual r=1 matrices, empty/zero-shift
  cases and omitted-factor/maximal-order controls retained.
- Targeted Lai–Sprang v1 theorem/equation/Proposition 2.3 reading accessed today;
  other source and binary-frontier limits retained from the 24 October weekly
  review. No broad search, new binary candidate, profile-collision rerun,
  expanded box, dependency/pin/runtime/security/schedule/other-checkout change.
  Full scope, exact statements, commands, hashes and development limits:
  results/2026-10-31-even-shift.md and companion evidence.
- Next identify transverse forcing/output response lost by empty slices of the
  fixed T(62,8)/T(126,8) collision at odd shifts. Reuse the completed stripping
  and target-to-product results; do not substitute generic packaging or more
  attainment witnesses. Parent handles authorized Raksasa reconciliation after
  verified push; this worker made no user-machine or schedule call.


## 2026-11-02 (Monday, Australia/Sydney): invertible odd-corner transport

- Scheduled 1 November 21:20 UTC = 2 November 08:20 AEDT. Matched the required
  runtime source-version binding; prepared env.sh/check.py passed before work
  and after refresh. Clean work at b2ce21c matched fetched expected origin/main;
  preserved work and created tracking main. Saved Start and latest 30 October
  weekly review available; Personal Context unavailable. No applicable AGENTS
  or .agents skill. Read current sources and the fixed missing-corner result.
- Stated rank-two-versus-new-datum question before code. For fixed F=B01 and
  corner borders L,W, the common internal solution space S and kernel S_L map
  bijectively to actual successor wide/tall relations. Their dimensions N+1
  and N-1 prove a canonical quotient isomorphism W/L -> W'/L'. Thus odd digit
  (1,1) carries every abstract missing line to a distinct next B01 line,
  uniformly for admissible odd primes, empty/singular blocks and r=1.
- Fixed F_5 certificate gives matrix [[2,1],[1,1]], determinant 1, hence
  lambda -> (2lambda+1)/(lambda+1). Actual inputs 0,4 map to 1,infinity;
  the second state's pole is retained. An exact representative lift of b
  failed in scratch work; the required quotient lift succeeds. No unproved
  surjectivity onto the full W is used. All six abstract lines checked without
  asserting their stream reachability. Original source endpoint remains 576.
- Classification: MATHEMATICAL PROGRESS on auxiliary sharpness structure,
  an ordinary lemma with independently checked finite algebra. No accepting word,
  new prime, uniform sharpness, characteristic-two result, Lean theorem or
  priority claim. No Lean source/build/audit or dependency change today.
- Certificate readback disables elimination, solvers and state recurrence;
  inverse minors, preimages, quotient coordinates and actual original-coefficient
  successors checked. Four new tests include regeneration, ten corruptions,
  empty/r=1 and a separate field. All 20 distinct focused tests pass; the
  existing correlated test's bare sibling import required discovery instead
  of the initial combined module invocation. Failed command/correction retained.
  Exact retained commands, times and hashes: results/2026-11-02-validation.json.
  Python standard library, exact arithmetic, deterministic, no random seed.
- Targeted Lai–Sprang 2606.00633v1 theorem/functional-equation/Proposition 2.3
  reread accessed 1 November UTC / 2 November Sydney; latest weekly review's
  other access/frontier limits retained. No broad search, new binary candidate,
  larger witness box, runtime/security/network/schedule/other-checkout change.
- Proof and scope: results/2026-11-02-odd-corner-transport.md. Next derive the
  remaining large square's simultaneous dependence on two copies of B11;
  retain correlations and poles. Parent handles authorized Raksasa reconciliation
  after push through cloud_threads; no direct remote shell or schedule call.


## 2026-11-03 (Tuesday, Australia/Sydney): actual bordered reconstruction in Lean

- Scheduled 2 November 21:20 UTC = 3 November 08:20 AEDT. Matched the required
  published runtime source-version binding; sourced prepared env.sh/check.py
  before work and after refresh. Pins, dependency HEADs, readiness and imports
  passed without installation/download. Clean work at 0ce2a34 matched fetched
  expected origin/main; preserved work, created tracking main, FF-only current.
  Read Start, bootstrap recovery, current README/TODO/log, actual source and
  latest 30 October weekly human-literature handoff. No applicable AGENTS/skill.
- Question stated before coding: prove the actual bordered sum/intersection and
  distinctness needed by the current quotient-line transport. BorderedRelation
  derives a nonzero border defect by duality and proved stacked injectivity;
  scaling that solution corrects every wide solution's last row. This avoids
  dimension assumptions. Unique wide preimages prove tall=intersection and
  adjacent-square distinctness. Actual stream hypotheses are prime p>2, full
  two-primary order and N distinct N-th roots; no target, inverse, dimension or
  no-invisible-vector premise is assumed in the stream theorem. Includes empty
  sizes, singular Hankel blocks and r=1. Uses existing raw coefficient convention.
- Four jointly realized squares determine the complete eight-relation tuple,
  even at different shifts/sizes. This enables checked border identities for
  projective transport; dimensions and the full isomorphism remain outside Lean.
- Classification: VERIFICATION/INFRASTRUCTURE PROGRESS on the 25 October ordinary
  argument, an essential current transport prerequisite. No new accepting word,
  uniform Delta_p=2N, prime decision, characteristic-two result or priority claim.
- Retained guarded preflight 25.083s, full build 3.055s, 9-headline/4-regression
  standard-only axiom audit 4.052s, 3 unchanged focused tests 1.046s. Empty F_3,
  actual singular F_3, F_5 and zero-stream negative controls pass. No expanded
  box or random seed. Existing Challenge.lean:37 placeholder is outside audited
  closures. New source/audit/root pass prohibited-token scan. Development syntax,
  import and module-visibility errors were corrected before accepted checks.
- Targeted Lai-Sprang 2606.00633v1 Theorem 1.2, equation (1.2), Proposition 2.3
  accessed 2 November UTC / 3 November Sydney. Other weekly access limits retained.
  No broad search or new binary candidate. Source/licence attribution inspected.
  Exact proof, hypotheses, commands, hashes, audit and limits:
  results/2026-11-03-bordered-reconstruction.md and companion validation/evidence.
- Next substantive work remains the remaining large square's simultaneous
  odd-digit dependence on two copies of B11. Reuse the completed reconstruction;
  do not repeat generic bridges or attainment witnesses. Parent coordinates
  Raksasa reconciliation after verified push and keeps its local schedule paused;
  no direct remote shell, schedule, environment/security/dependency change here.


## 2026-11-04 (Wednesday, Australia/Sydney): simultaneous corner conic

- Scheduled 3 November 21:20 UTC = 4 November 08:20 AEDT. Runtime source binding
  matched the controller's verified saved version. Prepared env.sh/check.py passed
  before work and after refresh. Clean work at 8212723, expected solresol origin,
  fetch/ancestry verified; preserved work and created tracking main, FF-only
  current. Read saved Start, bootstrap recovery, relevant actual source/licence,
  current roadmap and latest 30 October weekly human-literature review.
- Stated before coding: determine the simultaneous use of the same missing B11
  line in both odd-parent children, including possible projection kernels. An
  even-shift short-window binomial lemma excludes the extra invisible vector
  beyond the old nearly-square range. Two exact quotient isomorphisms have rank
  four. The output is a nonsingular conic of two-planes, with coordinates
  [s^2:0:s*t:-s*t:0:t^2], all parameters retained. Distinct outputs intersect in
  the fixed N-2 core, so another projective line pencil is ruled out. Includes
  every odd prime, empty/singular blocks and r=1; no extra response datum needed.
- Classification: MATHEMATICAL PROGRESS on auxiliary sharpness structure, an
  ordinary proof with independent finite evidence. No uniform accepting path,
  main-target advance, additional prime decision, characteristic-two result,
  Lean theorem or priority claim. No Lean source/build/axiom audit today.
- Fixed F_5 collision reused without a witness search. Rank-six constraints,
  independent output minor, rank-four quotient lifts and original-root-sum
  successor preimages prove the finite claims without solvers/recurrence in
  readback. Ten certificate corruptions and empty/r=1/separate-field controls
  pass; all abstract lines checked only in the prescribed contexts. Diagnostic
  double-wide identity checks on eight previously used inputs informed the
  row-budget proof; they are not exhaustive state evidence. Exact inputs,
  endpoints, commands/runtimes/guards/pins/hashes and test results are recorded
  in results/2026-11-04-simultaneous-corner.md and its validation record.
- Targeted Lai–Sprang 2606.00633v1 theorem/equation/Proposition 2.3 and Section 3
  accessed 3 November UTC / 4 November Sydney; unchanged sole displayed version.
  Weekly access limits retained; no broad daily search or new binary candidate.
  No install/download, dependency/runtime/security/network/credential/schedule,
  environment-publication, other-checkout or user-machine change occurred.
- Next: combine the conic and single-response projective map along actual
  correlated paths to force odd-shift terminal acceptance or identify an
  obstruction. Do not repeat settled simultaneous dependence or retired
  compressions. Parent handles Raksasa reconciliation after verified push and
  keeps its local schedule paused; no direct remote shell was used here.
