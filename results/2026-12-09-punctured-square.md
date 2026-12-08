# A repeat deletes the last Hankel row

Wednesday, 9 December 2026, Australia/Sydney.

**Every feasible query gives exactly one square class after a repeat.** This
holds over every odd prime field for the normalized Lai–Sprang stream, with
all root moments specified and the correlated wide child imposed. On the
adjacent digit the deleted row is interior. At one actual size-11 square
the same query gives multiple classes exactly in characteristics 3 and 5.

## Which equation does the relaxation remove?

Use zero-based indices, prime field `F_p`, and all `N=2^v₂(p−1)` roots.
Write `A_t(m,n)[i,j]=c(t+i+j)`, `U_m[i,z]=z^i`. A boundary pair
`(u,v)` is feasible when some x satisfies `Ax=U_m u` and `U_nᵀx=v`.
Here c is the original coefficient divided by N/2. At a fixed start d let
T be the (h+1)-by-h tall relation and B the (h+1)-square relation. Then
T^ω is the h-by-(h+1) wide relation. Indeed wide and tall annihilate
one another under `ω((u,v),(a,w))=u·w−v·a` by transposing their Hankel
blocks. Their dimensions N+1 and N−1 sum to 2N. The nearly square dimension
and unique-coefficient arguments include h=0. [Boundary relation, §1](2026-10-19-boundary-relation.md)

Start at `(q,k)=(b−1,h)`, b≥1 and h≥0. The digit (a,1), a∈{0,1},
gives shift `s=2b+a−1` and size `2h+1`. As in the 8 December query,
take the outer square at `t=2s+1` of size `n=4h+3`. Its even rows use
the tall child at s+1 on odd columns. In that tall child, the inner square
carries the even columns and has row parity a. The inner square at d=b+a
therefore uses outer rows `4i+2a` and columns `4j+1`, for 0≤i,j≤h.
The other coefficients enter these equations through the prescribed parity
moments. Replacing B by T^ω removes its last row and preserves all columns.
Interleaving the child vectors inverts both splits, so the relaxed problem
is exactly the outer system with row `J=4h+2a` deleted. Every other row,
including the full wide-child constraint, is imposed.

| Digit | Outer start | Deleted row J | Last coefficient of inner square |
|---|---|---|---|
| (1,1), repeat | 4b+1 | n−1 | x[n−2] |
| (0,1) | 4b−1 | n−3 | x[n−2] |

For a relaxed solution define `ρ=(Ax−U_n u)[J]`. Its class in T^ω/T
has intrinsic coordinates **(x[n−2],ρ)**. At the inner wide block its
coefficient vector is unique. Its last coefficient and its missing-row
residual both vanish exactly when truncating that coefficient gives a
solution in T. This induces an isomorphism from the two-dimensional quotient
to the coordinate plane. The inner residual equals the outer residual since
the two parity substitutions move the contributions of the other columns to
the right-hand side with coefficient one on the retained Hankel block.
The actual square line is ρ=0.

On a repeat the feasible domain is thus the *outer wide relation*
`R_t(n−1,n)`, restricted to the chosen query inputs. The difference of
two solutions of one query vanishes at all N roots and kills the first
n−1 Hankel rows. A nonzero difference polynomial would be divisible by
`X^N−1`, have degree at most n−1 and fractional order at least n at
shift t−1. Lai–Sprang Proposition 2.3 excludes it. This proves uniqueness
even for singular parent or child squares. Feasibility of a prescribed
query and vanishing of its residual are separate obligations.

## A dual test for an interior row

Let A be the full symmetric outer Hankel matrix, U=U_n, and S its actual
square relation. Let H_J be the subspace of actual pairs (α,β) whose
unique coefficient vector y has y[J]=0. The feasible domain after deleting
row J is **H_J^ω**. To see this, solve

    (Ax−ρ e_J, Uᵀx) = (Uu,v).

The left null vectors of the displayed map are exactly (y,−α) with
Ay=Uα and y[J]=0. Pairing these with the right-hand side gives the asserted
domain. More generally, every actual pair with coefficient vector y supplies

    y[J] ρ = α·v − u·β.

On a repeat H_J is the outer tall relation by zero-padding the last
coefficient. Its dimension N−1 inside the N-dimensional S guarantees a
solution with y[J]=1. For a feasible terminal query (0,e₁), with e₁
selecting root 1, the entire remaining obstruction is then α₁.

If some y[J] is nonzero, this determines ρ on the feasible domain. Then
the full equations and all moments fix x by stacked injectivity. If every
y[J] is zero, the same left-null test for `x ↦ (Ax,Uᵀx)` gives a solution
of `Ax=e_J, Uᵀx=0`. Its multiples vary the residual freely. Stacked
injectivity gives at most one x for each ρ. Every feasible query therefore
has p distinct classes, exactly one on the actual line. In this case
`H_J=S=S^ω`, so deleting the row adds classes without enlarging the query
domain. This criterion only uses coefficient vectors in correlated squares.

## A sharp control in every odd characteristic

Take (b,h)=(3,2) and digit (0,1), giving t=n=11 and J=8. Over F₅ the
entire relaxed root-3 domain consists of multiples of (1,3,0,3,3) in the
order (forcing, four moments). Its generator has classes (λ,4+λ) for all
λ∈F₅. Only (1,0) lies on the actual square line. An independent impulse
certificate, in ascending coefficient order, is

    x = (2,2,4,4,3,1,0,1,0,2,1),    Ax = 2e₈,    Uᵀx = 0.

In the r=1 comparison over F₃, (1,2,1,2,0,1,2,1,1,0,1) has the same
row values and both root moments zero. To exclude all other odd primes at
this control, write the zero-moment polynomial as `(X^N−1)Y`. Its degree
is at most 10, so N≥16 forces it to vanish. For smaller N the retained
integer equations on the 11−N coefficients of Y have entries
`c(11+i+j+N)−c(11+i+j)`. Each displayed minor uses all columns.

| N | Retained row indices | Signed determinant |
|---|---|---:|
| 2 | 0,1,2,3,4,5,6,7,10 | −1536 = −3·2⁹ |
| 4 | 0,1,3,5,6,7,10 | 5 |
| 8 | 3,4,5 | 1 |

Thus only 3 and 5 have a nonzero fibre direction at this interior puncture.
The matrix entries before reduction are independent of p at fixed N.
For the repeat from the *same* predecessor the outer start is 13, and
the last-row theorem applies in every odd characteristic.

## Checks and scope

`python3 -m search.punctured_square_class` (0.09 s, Python 3.12.14,
standard library) compares complete root-3 query/class graphs from nested
merges against direct original-root-sum systems over F₅. The four
(start,size) pairs are (11,11), (13,11), (253,35) and (509,35), with
inclusive coefficient endpoints 31, 33, 321 and 577. Both size-35
squares have rank 34. The integer minors use formal-series expansion
through index 31 and both Bareiss and rational elimination. The impulse
checks use only modular dot products. All inputs are deterministic.
[Exact replay](../search/punctured_square_class.py)

During discovery the F₅ zero-query projection was trivial at repeat depths
1–8 on P, S and both size-eight seeds. A search of prefixes of lengths
0–4 over all four digits from both seeds, followed by (0,1), also missed
the interior exception. A direct retained-row search with h=1,…,12 and
b=1,…,64, stopping at the first hit for each of p=5,3, found (3,2).
The certificate and full-rank minors settle that particular state.
The old checks `python3 -m search.wide_square_classes` (4.0 s) and
`python3 -m search.repeat_square_line` (4.3 s) reproduce the P/S controls.

The latest weekly human-literature report available in the checkout was
the [21 November handoff](2026-11-22-split-lines.md), with the
[13 November detailed review](2026-11-06-literature-review.md#13-november-2026-checkpoint).
Rechecked on 9 December Sydney, Lai–Sprang v1 (30 May) proves its lower
bound for any odd-characteristic field and irreducible P. Proposition 2.3
applies here over the prime field. Remark 1.3 identifies their r=1 series.
Badziahin–Pavlenkov–Zorin v1 (22 August) retains a nonemptiness premise for
its characteristic-two conclusion. This is an ordinary proof about
transport for the auxiliary sharpness question. Uniform Δₚ=2N and a
characteristic-two construction receive no conclusion here. [Lai–Sprang](https://arxiv.org/html/2606.00633v1) · [Badziahin–Pavlenkov–Zorin](https://arxiv.org/abs/2608.22078v1)
