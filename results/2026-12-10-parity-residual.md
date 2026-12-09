# One polynomial tests every root of an even-shift wide window

Thursday, 10 December 2026, Australia/Sydney.

A feasible terminal query on the [9 December repeat](2026-12-09-punctured-square.md)
always has **nonzero** missing-row residual. In fact, at any even shift with
a positive even number of retained rows in a block one column wider,
every feasible single-root query yields the
same normalized polynomial. From that polynomial, one filter evaluation per
root decides which queries are feasible and determines each feasible residual.

## Which parent can accept?

The outer start of a repeat is t=4b+1 and its size is n=4h+3. The Littlewood
shift is t−1. The [even-shift stripping theorem](../FunctionFieldLittlewood/EvenShift.lean)
rejects the size-n terminal square immediately. It also rejects the size-(n−1)
square at t, since stripping once gives even shift 2b and odd size 2h+1.
Consequently any wide terminal preimage has both a nonzero missing-row
residual and a nonzero final coefficient. A zero in the latter position
would truncate the preimage to the smaller square. This argument includes
the usual valuation r=1. The statements concern the external terminal
query (0,e₁). The forced internal queries in the 3–9 December calculations
can still pass on these squares. [Formal repeat lemma](../FunctionFieldLittlewood/ParityAdjoint.lean)

## A common polynomial for all feasible roots

Let p be an odd prime, N the full two-primary part of p−1, m an even shift,
and k≥1. Retain the first 2k rows of the (2k+1)-square Hankel block at
t=m+1. Write F(P,i)=∑ⱼ Pⱼ c(i+j), where c is the named stream. A root z
is feasible if some polynomial P_z of degree at most 2k has all 2k filters
zero and unit moment at z, with zero evaluations at all other N-th roots.
Write ρ_z=F(P_z,t+2k).

Multiplication by X−z kills the remaining moment. The resulting polynomial
is divisible by X^N−1, has degree at most 2k+1, and the filter identity

    F((X−z)P,i) = F(P,i+1) − z F(P,i)

gives zeros in its first 2k−1 rows and ρ_z in the last retained row.
The [even-shift short-window theorem](../FunctionFieldLittlewood/EvenShortWindow.lean)
forces a binomial multiple of this degree to be zero if all 2k rows vanish.
Thus ρ_z≠0. It also gives uniqueness by subtracting two polynomials with
the same row impulse. In particular, the polynomial

    D = (X−z)P_z / ρ_z

is independent of the feasible root chosen. Existence here is conditional
on a feasible root. Once D is known, form Q_w=D/(X−w) for each N-th root w.
**The w-query is feasible exactly when F(Q_w,t)=0.** Indeed the successive
retained filters of Q_w form a geometric progression with ratio w.
When the first vanishes, its next filter after the retained window is one.
The evaluations of Q_w at roots other than w vanish. If Q_w also vanished
at w, the short-window theorem would kill Q_w, contradicting that next row.
Normalizing Q_w by Q_w(w) therefore gives the required preimage. Conversely
uniqueness of D identifies Q_w with P_w/ρ_w whenever w was feasible.
In particular, the missing-row residual equals **1/D′(w)** at each feasible
root, since Q_w(w)=D′(w). At an infeasible root the derivative may vanish.

The impulse construction, uniqueness, geometric-row test and equivalence
with the complete polynomial moment query are kernel-checked. The derivative
notation above is the ordinary product rule. [Lean proof](../FunctionFieldLittlewood/AxisImpulse.lean)

## What the two children can force

Write A for the full parent square and U for its root-evaluation matrix.
Given a wide preimage x of (u,v), let ρ be the missing-row residual. For
any square adjoint Ay=Uα, symmetry gives

    y[last] ρ = α·v − u·(Uᵀy).

The corresponding identity holds at any single deleted row. A last-row
adjoint with y[last]=1 exists because the transpose of the injective wide
stack represents its omitted-row functional. For a zero-input query with
moment v, the normalized values α·v are a singleton if v is wide-feasible
and are the entire field otherwise. For the latter implication, a separating
tall adjoint has nonzero pairing with v. Zero-pad it and add its multiples to
a normalized adjoint. [Proofs for singular and invertible squares](../FunctionFieldLittlewood/BorderedRelation.lean)

For a feasible e₁, write ρ for its scalar. The squaring map has fibre
{1,−1} at 1 and the primitive feedback weight there is zero. Hence the
actual even-row and odd-row child forcing amplitudes at root 1 of a
normalized adjoint are (ρ+d,ρ−d), with d=α at −1. If e₋₁ is feasible,
d is its missing-row residual. Otherwise every d in the field occurs.
Thus the single quotient test at −1 determines whether either child's
amplitude is fixed. Their sum is always 2ρ. Normalization fixes the last
coefficient of the even-column adjoint half when n is odd.
[Checked child identification](../FunctionFieldLittlewood/ParityAdjoint.lean)

## Direct controls

Here c is divided by H=N/2, so raw-stream residuals are H times the listed
values. Roots are in ascending field order. “Child pair” refers to the two
adjoint root-1 inputs. The final control uses the [published accepting
window](../FunctionFieldLittlewood/Sharpness.lean) at odd shift 311.
The even-shift impulse theorem applies to the first four controls.

| p | start t | size n | inclusive last index | feasible roots | ρ₁ | child pair |
|---:|---:|---:|---:|---|---:|---|
| 3 | 17 | 3 | 21 | 1 | 1 | (1+d,1−d), all d |
| 5 | 2005 | 259 | 2521 | 1 | 4 | (4+d,4−d), all d |
| 3 | 3 | 5 | 11 | 1,−1 | 2 | only (0,1) |
| 5 | 47 | 21 | 87 | 1,2 | 4 | (4+d,4−d), all d |
| 5 | 312 | 12 | 334 | 1 | 0 | (d,−d), all d |

The F₅ repeat follows the (62,8) seed with digits (1,0),(0,0),(0,0),
giving (q,k)=(500,64) before the repeat. The four pairs
(F(Q_w,t),D′(w)) are (0,4),(4,0),(1,3),(3,2). Its terminal preimage has
final coefficient 3 and residual 4. All five child splits occur on this
same square, including (0,3) and (3,0). In the F₃ repeat, x=(0,2,2)
gives Ax=(0,0,1) and root moments (1,0). The size-five F₃ control shows
the fixed-pair alternative, while the size-21 F₅ control produces the
same impulse from two distinct roots with residuals 4 and 1.

`python3 -m search.axis_impulse` (about 1.2 s, Python 3.12.14, standard library,
deterministic) solves direct whole-block systems using the original root
sums, reads the rows back against an independent formal-series expansion
and checks both child rectangles for every displayed forcing pair. Every
root was checked against its own wide moment system in the four impulse
controls. `python3 -m search.punctured_square_class` (0.07 s) replayed the
previous repeat and interior controls. [Exact replay](../search/axis_impulse.py)

Discovery first tested b=1,…,64 and h=0,…,7 over 3,5,13 and found the
small F₃ repeat. To test nonvacuity at N=4, prefixes over the four digits
were applied to the two size-eight seeds, stopping at the first feasible
outer repeat within depth four per field. This located the displayed F₅
control at depth three and an additional recursive hit over 13 at depth
four (start 3993, size 527). Only the F₅ hit was used for the direct N=4
repeat proof of nonvacuity. The fixed-pair and second-root controls came
from testing m=0,…,159 and k=1,…,16 (start 2m+1, size 2k+1), stopping
at the first positive-root and second-root coincidence in each field.
These bounded discovery checks make no frequency or coverage claim.

## Verification and research decision

Lean 4.35.0, mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` and the
manifest pins passed the published runtime checker. The full default
`lake build` took 9.14 s. A separate `lake env lean` import and
`#print axioms` audit of the 13 pairing, child and impulse results reported
only `propext`, `Classical.choice` and `Quot.sound` (4.15 s). Commands
used the installed absolute binaries, Littlewood's prepared cache, two
Lean threads and the saved resource guard. The existing warning at the
Challenge declaration on line 37 is independent of these results.

The latest weekly human-literature handoff located in this checkout was
[21 November](2026-11-22-split-lines.md), with the [13 November detailed
review](2026-11-06-literature-review.md#13-november-2026-checkpoint).
Rechecked 10 December Sydney, Lai–Sprang v1 (30 May) proves the lower bound
for every odd-characteristic ground field and irreducible P. Proposition 2.3
uses the full two-primary order over the prime field. Theorem 3.1 of
Badziahin–Pavlenkov–Zorin v1 (22 August) assumes an exceptional series
exists for its any-q conclusion. The explicit family in Theorem 3.2 has
odd q. [Lai–Sprang](https://arxiv.org/html/2606.00633v1) ·
[Badziahin–Pavlenkov–Zorin](https://arxiv.org/html/2608.22078v1)

This is mathematical progress on the auxiliary sharpness problem.
Retire terminal cancellation on an even-shift repeat. The next transport
question is whether an even-shift child's impulse and its first quotient
filters determine the *forced* query consumed by an odd-shift parent.
Compare an accepting odd-shift path with its rejecting switch, retaining
the actual parent forcing and both child constraints. Impulse existence
and the signed test leave uniform Δₚ=2N and the characteristic-two
construction unresolved.
