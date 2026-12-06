# The square sibling selects the successor tall query hyperplane

Monday, 7 December 2026 (Australia/Sydney). All numerical statements use
the normalized Lai–Sprang stream over F₅ and root order (1,2,3,4).

**The full tall split graph, phase and exact size do not determine which
tall queries pass after one repeat.** At the original seeds (q,k)=(62,8)
and (126,8) the tall rectangles themselves coincide. Their square siblings
select two different successor query hyperplanes. For these seeds the
correspondence between the algebraic square completions and successor
hyperplanes is injective. At Sunday's depth-six predecessors the particular
separating query tests precisely the singular square completion. A repeat
is the digit (1,1), which sends (s,k) to (2s,2k+1).

## Which line does a query require?

Write s=q+1 and let T and B be the tall (k+1 by k) and square (k+1 by k+1)
relations at shift s+1. They consist of pairs (u,v) of input amplitudes
and root moments. The form is ω((u,v),(a,b))=u·b−v·a. Square symmetry and
padding a tall coefficient vector by zero give T ⊂ B ⊂ T^ω. In these
examples dim T=3 and dim B=4. Consequently the square specifies a line
ℓ=B/T in the plane T^ω/T. The November results gave this plane and
distinguished other full-square responses of the same seeds. The issue here
is whether the further projection to allowed tall queries loses that
distinction. [Earlier collision](2026-11-01-sunday-integration.md)

For a successor query (c,v₁,v₂,v₃,v₄), set a=(v₁−v₄)/2 and b=(v₂−v₃)/4.
These are the outer odd moments at roots 1 and 4. Thus the inner moments
at root 1 satisfy e₁=(a+b)/2 and o₁=(a−b)/2. The outer even moments at
roots 1 and 4 supply the two remaining sums without restriction.

Use the odd-start merge at 2s+1. Enumerate (u,o) in T with u₁=c and the
specified o₁. For z=2,3 put e_z=−2z^(−s)u_z. The possible inner square
points have the form

    h = (4c, −3·2^(s+1)o₂, −3·3^(s+1)o₃, h₄ | e₁,e₂,e₃,e₄).

Here h₄ and e₄ are free. In particular u₄ and h₄ are the sum and twice
the difference of two free primitive amplitudes. Their change of coordinates
is invertible over F₅. This accounts for every inner constraint before
requiring h∈B. First require h∈T^ω. The remaining test is [h]∈ℓ.

For each tall input in this report the linear system before reduction has
only the zero lift for the zero query and has a lift for each standard basis
query. Enumeration over the three tall coefficients and the two free scalars
checks these precise statements. Linearity then gives **one lift for every
query** and a linear class map F from the query space to T^ω/T. Its rank is
two in each case below. Therefore the successor hyperplane is F⁻¹(ℓ);
all six abstract lines give distinct hyperplanes. Only the actual correlated
siblings stated here are asserted to occur. A singular lift system elsewhere
would require retaining its entire feasible class set.

## The size-eight collision has a direct Hankel readback

At s=63 and 127, take the common T and reduce h by its echelon basis as in
the November record. Its three pivots are the first three inputs. Use the
remaining input at root 4 and moment at root 1 as coordinates. With
M=v₁+2v₂+3v₃+4v₄ the common class map is

    F(c,v) = (3c+2M, 4c+3M).

Its determinant on (c,M) is 1 modulo 5. The two data sets have equal
(s mod 8,k), equal T, and equal complete graphs on the current query and
its four primitive split coordinates. Both computations use their own square.

| q | Actual square line | Tall equation after one repeat | Value at (1,2,0,0,0) |
|---:|---|---|---:|
| 62 | span(1,0) | c+2M=0 | 0 |
| 126 | span(0,1) | c+4M=0 | 4 |

For an independent check, the two successor rectangles have 18 rows and
17 columns at t=127 and 255. For unknown coefficients x₀,…,x₁₆ and
primitive forcing amplitudes A,B, check the 18 equations

    Σⱼ c(t+i+j)xⱼ − 2ⁱA − 3ⁱB = 4ⁱ       (0 ≤ i < 18),

together with Σxⱼ=1 and Σ4ʲxⱼ=0. These last values are the two odd
moments for the displayed query. At 127 the stored solution satisfies all
20 rows. At 255 the stored dual row kills all 19 columns and gives 2 on
the right-hand side. The readback evaluates the original root sums through
indices 160 and 288 inclusive. It only needs dot products after the vectors
have been supplied. This separates actual tall decisions even when the
whole predecessor split graph is retained.

## Sunday's depth-six separator

Use exactly P and S of the 6 December log, at six extra repeats. In the
echelon remainders of these T use (input at root 4, moment at root 2).
Writing d=v₁−v₄ and f=v₂−v₃ gives the following two maps.

| Path | F(c,v) | Actual ℓ | F(0,1,4,0,0) |
|---|---|---|---|
| P | (3d+3f, c+3d+2f) | span(0,1) | (0,1) |
| S | (3c+d+f, 2c+2f) | span(1,4) | (0,3) |

On the whole slice c=0, f=−d the query passes for every completion when
d=0. For d≠0 it passes for exactly the vertical line on both paths. To see
its meaning, each T has injective projection onto its three-dimensional
input domain. A remainder with first coordinate zero has all four inputs
zero. The vertical completion is exactly the one adding a nonzero moment
at zero input. For an actual square this is equivalent to a singular
Hankel block. Every kernel coefficient vector produces a zero-input point,
and the established stacked injectivity excludes a nonzero kernel vector
with all root moments zero. Thus the depth-six query detects square
singularity on this slice. General queries distinguish the full pencil.

The matching test of 5 December gives the normalized annihilators below,
with input coordinates followed by output coordinates on each child.

| Path | Tall row | Square row | Successor query row |
|---|---|---|---|
| P | 1000,3210 | 1240,1000 | 01144 |
| S | 2120,0410 | 2440,4310 | 01324 |

These agree with forward projection and with the line preimages above. At
depth six we also checked both full child spaces by the separate exterior
recurrence in periodic forcing and residue coordinates, seeded from formal
series through indices 144 and 80 respectively. Dense readback is confined
to the small seeds. All computations are deterministic.

## Why matched rows exhaust the projected annihilator

There is an ordinary finite-dimensional converse to Saturday's sufficient
matching test. Let X contain the unrestricted merge variables before imposing
either child membership. The three input amplitudes, inner even and odd moments
and two free outer even moments give such a parametrization here. Let m₀,m₁
send X to the child boundary spaces Y₀,Y₁, let R₀,R₁ be the actual child
subspaces, and let P send X to the query space. All maps are linear, including
the forcing coordinate c. Define H(x)=(m₀(x) mod R₀, m₁(x) mod R₁).
Then the allowed query space is P(ker H) by the merge equations above.

A query covector λ vanishes on P(ker H) exactly when there are child
annihilators αᵢ∈Rᵢ⁰ satisfying λP=α₀m₀+α₁m₁ on all of X. Indeed, define
a functional on im H by H(x) ↦ λ(Px). Vanishing on ker H makes this
well-defined. Extend it to the direct sum of the two quotients by extending
a basis, and pull its two components back to Y₀ and Y₁. They have the
required sum and annihilate their respective child subspaces. Conversely,
the sum vanishes on ker H. Equality on the free moment and amplitude
coordinates is precisely the matching condition. This proof allows rank loss
and gives existence even when several row pairs produce the same query row.
It supplies a formalisation target independent of the finite rank-two charts.

## Reproduction and scope

Run `python3 -m search.repeat_square_line` (Python 3.12.14, standard
library, approximately 4.2 seconds). The two long paths use the prescribed
50 and 68 initial repeats, the published suffixes, and six extra repeats.
The calculation varies the algebraic square line only after fixing T. The
existing fraction-free regression (`python3 -m search.fraction_free_block`,
9.9 s) includes the r=1 control. The corner tests also passed
(`python3 -m unittest discover -s tests -p 'test_*corner*py'`, 10.7 s).
There is no search over prime bounds, words, or truncation lengths.

This is exact auxiliary mathematical progress on the transport problem for
the odd-characteristic sharp constant. The next incidence to test is whether
a split from the wide child has the class required by the actual square
when the tall condition passes. Current tall solubility alone cannot decide
joint acceptance. Uniform Δₚ=2N, the r=1 comparison and the separate
characteristic-two construction receive no new conclusion. The proof and
finite checks here are outside Lean.

The latest in-tree weekly human-literature handoff located was 21 November,
with a detailed 13 November checkpoint. On 7 December Sydney we verified v1
(30 May 2026), Theorem 1.2. Its positive lower bound for the named series holds over any
odd-characteristic ground field and for every irreducible P.
Sharpness for that series is an additional question. We made no new
characteristic-two frontier or priority assessment.
[Weekly handoff](2026-11-22-split-lines.md) · [Lai–Sprang v1](https://arxiv.org/html/2606.00633v1)
