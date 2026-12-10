# The forced wide relation and the obstruction at a switch

Friday 11 December 2026, Sydney. Does Thursday's root impulse determine a
child's response to actual nonzero forcing? Yes throughout its domain of
existence, but the two children of interest (one on each path) both lie
outside that domain. The rejecting switch already fails before restoring
the last child row.

## Forced quotient criterion (ordinary proof)

Use the [10 December notation and theorem](2026-12-10-parity-residual.md).
At odd start t let n=2k+1, k positive, A the symmetric n-square, U its
root-power matrix (rows indexed by coefficient position). Suppose a
normalized impulse D exists: it has degree at most n, vanishes on all N
roots, and its n−1 filters starting at t are (0,...,0,1).
Set Q_z=D/(X−z), g_z=F(Q_z,t), h_z=D′(z). Then the **whole wide
relation** consists exactly of the pairs (u,v) for which

    h_z u_z − g_z v_z is constant as z ranges over the N roots.

Indeed AQ_z=g_z U_z+e_last by the filter recurrence, including its final
unit impulse. UᵀQ_z=h_z e_z. For a solution x write Ax=Uu+ρ e_last
and Uᵀx=v. Pairing x with AQ_z and using symmetry identifies the displayed
constant as x_last−ρ [X^n]D. This includes the case of a degree drop.
For every z the pair (h_z,g_z) is nonzero: otherwise Q_z is a binomial
multiple with n−1 vanishing filters and degree ≤n−1, killed by the
even-shift short-window theorem, contradicting AQ_z=e_last.
Hence the N disjoint scalar functionals are independent and constancy
cuts out a space of dimension N+1. Conversely the retained n−1
equations on (u,x) have nullity at least N+1. Projection to (u,Uᵀx)
is injective by the same short-window theorem. Inclusion and dimension
now give equality. This works at r=1 as well. It decides wide feasibility;
a square solution requires ρ=0.

With the independent direct impulse values from 10 December, the
recursive relation at (p,t,n)=(5,2005,259) gives the common value 4
on its first reduced basis row and 0 on its other four. At (3,3,5)
the corresponding list is 2,0,0.

## Why the criterion cannot decide the separator by itself

Take the [previously verified separator](../search/separating_suffix.py)
from seed (126,8), fifty (1,1) digits, then (1,0) or (1,1), followed
by (0,1),(1,1),(1,1). On both paths the odd-row child starts at
1143914305352105983. Its square size k is 81064793292668923 on the switch
and 81064793292668927 on the repeat. Delete its last row, retaining
indices 0 through k−2 and columns 0 through k−1 (inclusive).
Each resulting relation has dimension five. On **every** pair of
distinct roots its projection to the four forcing and moment coordinates
has rank four. Thus no nonzero linear constraint supported on two roots
holds. The criterion would give such a constraint for every pair. Neither
child admits D, even if one tries to construct D without an axis witness.

For parent root moments (1,0,0,0), write the even and odd half moments as
(3,a,b,0) and (3,c,d,0) in ascending root order. These forms follow by
adding and subtracting the evaluations at opposite roots. Both children
have zero forcing at ±1 and primitive forcing equal to 3 times the
opposite primitive pair, by the phase-four parity formula for the
H=N/2 normalized stream. Enumerating the 625 possible shared splits:

| path | split (a,b,c,d) demanded by even-row sibling | odd-row wide feasible splits | odd-row square feasible splits | jointly feasible after deletion |
|---|---|---:|---:|---:|
| switch | (2,4,4,2) | 5 | 0 | 0 |
| repeat | (4,1,3,0) | 5 | 1 | 1 |

In particular the accepting odd-row child consumes forcing (0,2,3,0)
and outputs (3,3,0,0). The switch consumes (0,1,2,0) at the sibling's
split and cannot deliver (3,4,2,0) even after deletion. Compare
the full coupled equations next: restrict the three wide annihilators
to primitive forcing at the sibling's split and ask which combination
transports through the preceding digit. A separate quotient for each
root cannot describe these unrestricted wide relations.

The deterministic standard-library replay is
`python3 -m search.forced_quotient` (0.17 s, Python 3.12.14). It uses
exact recursive finite-field relations, without allocating endpoint
Hankel matrices. The existing `python3 -m search.separating_suffix`
independently checked the full parent decisions by integral exterior
recurrence (1.85 s). `python3 -m search.axis_impulse` replayed the direct
small controls (about 1.1 s). No random sampling or Lean proof of the new
criterion. The prepared runtime passed its readiness check.

The latest weekly handoff located in the checkout was [21 November](2026-11-22-split-lines.md).
Checked 11 December Sydney: [Lai–Sprang v1](https://arxiv.org/abs/2606.00633v1)
proves failure for every irreducible P in odd characteristic.
[Badziahin–Pavlenkov–Zorin v1](https://arxiv.org/abs/2608.22078v1)
requires a nonempty exceptional set for its arbitrary-q conclusion.
This result concerns auxiliary sharpness for the odd-characteristic
example. Uniform Δ_p=2N and a characteristic-two construction remain unresolved.
