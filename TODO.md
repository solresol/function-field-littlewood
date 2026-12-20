# Research roadmap

## 21 December decision

The fourth moment alone fails on the reachable switch at 52 repeats.
For the normalized probe on the (126,8) cycle, coordinates {1,3}
decide compatibility on both exits for all L≥50. Next derive a criterion
from the split equations explaining why equality on that pair suffices,
or exhibit a different reachable cycle where it fails. Keep the terminal
acceptance step separate from this local membership test.

## 19 December decision

The repeat rejects the probe because its individually feasible children force
opposite fourth moments. Next derive the odd child's fourth-coordinate
restriction from its primitive moment equations along the repeated prefix.
Test whether that restriction, together with the common even response,
suffices to distinguish a family of prefixes.

## 18 December decision

At the switch the odd sibling imposes the detection law. Next derive
when the primal probe e₁−C₂−C₃ belongs to that child relation from
its preceding parity merge, retaining the matched repeat as a negative
control. This would explain when the local criterion survives transport.

## 17 December decision

At the fixed switch, the first odd-subtree detection of X occurs at
suffixes 00 and 01, two splits below the odd summand. Next explain the
opposite nonzero coefficients from the two sibling annihilators: find
a criterion on their shared moment restrictions forcing a nonzero
root-one coefficient on the even grandchild. Cancellation then determines
its sibling. Test the criterion against the repeat before extending it to
other prefixes. The transport along each path is now kernel-checked.

## 16 December decision

At the fixed switch, the odd summand's zero parameter term splits uniquely
as D and −D, where D=−v₁+v₂+v₃−v₄. The four terms together require exactly
x−y, the output sum and D. The initial substitution already factors through these three
quantities at every depth. Next determine when the odd branch can see X:
trace the sole incoming 2X forcing coordinate through root squaring and
test its pairing with the normalized child rows. Distinguish vanishing by
the forcing map itself from cancellation imposed by the child annihilator.

## 15 December decision

The normalized-lift uniqueness criterion from 14 December is now an iff
in `ProjectedCovectors.lean`. At the preceding merge, pull back each of
the two specified summands. Check the kernels of the individual moment
restrictions and the intersection of their images before attributing
parameter dependence to either side. If a test fails, exhibit a cancelling
pair and check whether its parameter part changes the attribution.

## 14 December decision

At the fixed switch the wide relation forces b for every forcing/output,
with unique shared covector (4,4,4,2) on the even side. The repeat permits
every b even at fixed forcing/output. Next pull the *even and odd summands*
in the 14 December log through their respective preceding parity merges.
Test whether the zero parameter term on the odd side persists or whether
both sides acquire cancelling parameter terms. Formal lemma: disjointness
of the two child row spaces on moment variables makes a normalized lift
unique after specialization when each child's restriction is injective.
[Calculation and scope](RESEARCH_LOG.md#monday-14-december-2026-sydney)

## 13 December decision

Retire separate child projections for the switch. Each allows all 625
splits; only their shared inner moments force b=4. Next compute which
common inner covectors lift the b-coordinate at successive preceding
digits, and whether their affine constants predict switch versus repeat.
Formal lemma: on a nonempty parity fibre, a prescribed coordinate is
constant iff paired child covectors cancel on the shared variables and
sum to that coordinate on the outer split. Carry the constant through
the same identity. [Derivation and scope](RESEARCH_LOG.md#sunday-13-december-2026-sydney)

## 12 December decision

The forced switch has a one-coordinate obstruction one digit deeper. Its
square and wide grandchildren force distinct values of the even-half root-3
moment. On the repeat the wide line contains the square split. Next derive
the criterion for a coordinate to be constant on the wide fibre along the
preceding digit, and test whether its transported value differs from the
square's on the switch. Preserve the prescribed output and both forcing
amplitudes. [Proof and finite evidence](RESEARCH_LOG.md#saturday-12-december-2026-sydney)

## 11 December decision

The normalized impulse decides all forced wide queries when it exists. Both
separator children have full two-root projections, which rule out that
impulse. The rejecting sibling split fails even with the final row removed.
Next pull the coupled wide annihilators back along the preceding digit at
the actual primitive forcing. [Proof and replay](results/2026-12-11-forced-quotient.md)

## 10 December decision

Retire terminal cancellation at a repeat. The odd-size square at even shift
rejects, and a feasible terminal preimage has nonzero residual and nonzero last
coefficient. A reachable F₅ repeat has residual 4 with all five pairs of
child forcing amplitudes of sum 3. More generally one polynomial from a
feasible root decides every root-axis query of the even-shift wide window
by its first quotient filter. [Theorems and controls](results/2026-12-10-parity-residual.md)

Next test what the impulse predicts for the actual forced query in a child
of an **odd-shift** accepting parent and its rejecting switch. Keep nonzero
forcing and the shared split. The one-row theorem covers zero forcing and
unit moments. Derive the correction for a forced query, or find equal
impulse data with different forced responses. The r=1 comparison and characteristic-two screening
criteria continue to apply.

## 9 December decision

Close the multiple-class search after a repeat. For every odd prime the
relaxation deletes the final parent equation, so the outer wide relation
is the feasible domain and each feasible query has a unique class.
The adjacent (0,1) digit deletes an interior row. At start and size 11
the fibre has positive dimension exactly at 3 and 5.
[Proof and certificates](results/2026-12-09-punctured-square.md)

Next target the missing scalar on the feasible domain. For the terminal
query (0,e₁), a repeat's residual equals the root-1 forcing amplitude
of any adjoint square solution normalized to have final coefficient 1.
Pull this normalization through the two parity children on a known
accepting path and a rejecting control. Test whether an inherited child
equation forces that amplitude to vanish whenever the target is feasible.
For Lean, prove the deleted-row pairing identity for symmetric Hankel
blocks. Together with wide-preimage uniqueness it gives a one-row
acceptance test even for singular squares.

## 8 December decision

The matched-row converse and normalized rejection criterion for an odd
merge are now kernel-checked. On the original P and S query domains the
wide restriction leaves exactly one square class per feasible query.
On S it selects different square lines for the joint-fail and joint-pass
queries. [Domains, equations and proof](RESEARCH_LOG.md#tuesday-8-december-2026-sydney)

Determine when this uniqueness survives a repeat. Set the external query
to zero, relax the relevant square to T^ω, and project the remaining
wide-compatible splits to T^ω/T. The image is exactly the direction space
of each nonempty class fibre. Find a reachable state with a nonzero image,
or prove a structural condition on the two parity children that kills it.
Track the domain of feasible queries separately. A unique class decides
acceptance only after comparison with the actual square line.

## 7 December decision

Retire repeat updates from even the entire tall split graph and phase.
The two size-eight seeds have the same tall graph and give different
decisions after one repeat. At Sunday's depth-six collision the separating
query detects square singularity. General tall queries on each of these
charts distinguish every line in the square completion pencil.
[Derivation and direct readback](results/2026-12-07-repeat-square-line.md)

Next impose the wide child's affine split constraint *before* projecting
the tall solutions to the square quotient. On the 3 December tall-pass,
joint-fail and joint-pass queries, determine whether the feasible class
set is empty or misses the actual square line. The next formal lemma is
the dual converse to matched-row sufficiency proved on paper in the
linked calculation. Factor a projected query functional through the two quotient maps by their common kernel, allowing
singular children and a nonunique covector pair.

## 6 December decision

Retire deterministic repeat updates from the current tall hyperplane and
phase alone, even on the two published paths (see the 6 December log).
Compare the two depth-six predecessors directly: pull the separating
successor query (0,1,4,0,0) back through both correlated children and test
which child covectors distinguish it. Apply Saturday’s sufficient matching
test to verify candidate rows. The remaining formal step is its converse:
show that every projected query annihilator pulls back into the span of
the two child annihilators under the actual parity maps.

## Review weekly human literature findings before choosing research

Before choosing research on each run, review the latest findings from the
separately scheduled weekly human-authored literature check for this exact
problem and its key sublemmas. Reuse those findings; a fresh search on every run
is not required. The weekly check should prioritize new and revised arXiv papers
and relevant mathematics, theoretical computer science and computational journals,
and broaden beyond familiar authors and sources.

Keep a dated source record in the research notes: source URLs, paper versions
and access dates, changes since the previous check, whether each finding is a
proved result, computational evidence or an unverified claim, and its effect on
the next research choice. Read the actual theorem hypotheses and match them to
this project's formulation; similar titles do not establish equivalence. Other
bots' claimed results are not established progress. Reuse and cite applicable
results with license and attribution respected, and retire superseded searches
while preserving the record of retired hypotheses and existing proof standards.
If the weekly findings are missing, stale or sources are unavailable, record that
limitation rather than claiming no progress elsewhere. This requirement alone
is not evidence that a literature check occurred. Do not contact authors, change
dependencies or broaden the research target without authorization. This section
does not enable or modify any schedule.

## 5 December decision

Track the space of matching tall/square annihilator pairs before projecting
to the tall hyperplane. On the two repeat endpoints the normalized pair is
unique and the root-1 input coefficients decide whether the external forcing
disappears. Determine whether the matching-row space itself closes under a
repeat or requires extra child rows. A general converse to the matching test
would justify computing the entire successor annihilator this way. Keep
the independent wide constraint for joint acceptance.

## 4 December decision

The tall axis hyperplane changes chart on S after one repeat. Retire
compression to c and Σ z v_z. Determine whether its successor covector
is determined by the previous tall hyperplane and phase, or whether the
eliminated split map enters: pull the successor annihilator through the
correlated merge and identify the required child covectors. Keep the
wide compatibility constraint for any joint acceptance claim.

## 3 December decision

For the two identical-query comparisons on the original collision rectangles,
extract a tall-child incompatible linear equation on P and the forced split
on S. Seek a formula in the tall boundary relation that persists under a
repeat. Retain the wide-child compatibility test: on S the query (3,3400)
has a unique tall split yet fails jointly. See the 3 December log.

## 2 December decision

At the two collision endpoints the last second-child query lies on the
root-3 axis. Pull that input line and its output coset back one digit
through the *preceding* child relations. Determine what data at the
original collision distinguish their responses to this common direction.
Keep nonprimitive constraints on singular first-child charts: C, repeat 1
passes both primitive output tests with a unique split and still rejects.

## 1 December decision

For each of the two repeat digits in the 30 November collision, determine
where the first child Hankel determinant is a unit. On that chart use
`relation_even_target_one_split_iff` to pull back the exact second-child
input and requested output. At a singular first child retain the full
relation. Compare the quotient classes along both paths before proposing
a closed transition.

## 30 November decision

Retire the four square input domains and zero-input moment spaces as a
complete transport state. The [two-step collision](RESEARCH_LOG.md#monday-30-november-2026-sydney)
retains all eight subspaces. Trace the two repeat digits backwards to
identify which evaluations of the quotient maps D → F₅⁴/V enter the
normalized terminal equations. Test those evaluations on the rejected
switch before proposing a closed transition. Uniform Δₚ=2N remains open.

## 29 November decision

Retire projector necessity from the last three digits and invertible
nonprimitive blocks at five. At both known accepting endpoints the
primitive return fixes the forced vector, with distinct transverse
eigenvalues. Next test whether a parent-state relation transports the
normalized fixed line together with the prescribed nonprimitive output
across a digit, including the rejected switch as a control. The next
formal lemma should identify the four graph-block equations with actual
phase-four merge membership, enabling use of
`primitive_graph_split_iff` on stream states. Uniform sharpness remains open.

## 28 November decision

At the accepting separator the primitive return T₁T₀ is a rank-one
projector onto the forced line. Derive its trace-one and determinant-zero
conditions from the two preceding merges, or find a correlated graph
state where the accepting fixed vector survives with a different second
eigenvalue. A fixed vector alone does not force idempotence. Check the
nonprimitive output constraint separately.

## 27 November decision

Retire terminal-language equivalence of the switched and repeated states
on the two F₅ cycles. A shortest separator and its child equations are in
the [27 November log](RESEARCH_LOG.md#friday-27-november-2026-sydney).
Next isolate the equality of the two restricted row spaces on the accepting
path. Does a symmetry of the preceding (0,1),(1,1) merges force this
equality under explicit hypotheses on the two incoming relations? Such a
criterion could explain acceptance without transporting a 15-cycle to
other primes.

## 26 November decision

The rank-independent stacked-column test is formalised in
`shared_split_iff_stacked_column_span`. Apply it to the restricted child
matrices when comparing a switched F₅ state with a repeated state. Seek a
distinguishing suffix or a transition-closed relation preserving that test.
Equality of the current terminal decisions alone cannot establish equality
of the languages.

## 25 November decision

Retire immediate exits from both repeated rays as a prime-uniform selector.
At five, even a prefix-dependent choice among all four final digits fails
at every length. Next ask whether a switched state and a repeated state
agree on their entire terminal language via a transition-closed relation.
A separating suffix would refute that stronger obstruction. A formal
bridge for singular switches should express common affine feasibility
as membership of the h-column in the span of the four split columns of
the stacked restricted matrices, with arbitrary child ranks.
[Calculation and limits](RESEARCH_LOG.md#wednesday-25-november-2026-sydney).

## 24 November decision

The affine-slice decision for certified child lines is kernel-checked in
`two_merge_line_slice_iff`. For a changed digit at a recurrent state, derive
the projected child spans from the actual restricted matrices. A nonzero
maximal minor should identify the kernel with the signed cofactor line,
including a line with first coordinate zero. Where all maximal minors vanish,
use the full residual. Seek a switch for which the resulting acceptance
condition can be proved across primes.

## 23 November decision

Both repeated (1,1) rays reject at every length over F₅. Retire this pair
as a selector covering all admissible primes. Test a change of digit at a
recurrent state for a compatibility condition that can be transported across
primes. The ideal of full minors alone already loses successor information.
The next formal lemma remains the affine-slice criterion for nonzero cofactor
lines, including singular first coordinates. [Cycle proof](results/2026-11-23-ray-cycles.md).

## Research priorities and progress criteria (22 November update)

The [fourth-merge calculation](results/2026-11-22-split-lines.md) closes
the (3,7)/(6,5) specialization below. Retire length four as an accepting
selector on either ray. Test whether the ideal generated by the full
two-by-two minors of the two homogeneous lift lines admits a recurrence
under (1,1), including primes where their first coordinates vanish.
A mere extension of the length table would leave this question open.
The next formal lemma should characterize membership on the affine slice
h=1 from two nonzero cofactor lines, covering singular first coordinates.

The [21 November Lean criterion](FunctionFieldLittlewood/MergeResidual.lean)
eliminates both inner splits and the shared outer split without division.
Next specialize its paired quotient to component pairs (3,7) and (6,5)
at the next first-square merge and evaluate the class of τ. Seek a
prime-uniform constraint or an actual singular specialization distinguishing
rejection within a child from incompatibility of their outer splits.

The [20 November paired-covector lemma](results/2026-11-20-paired-covectors.md)
forces two-child cancellation on at least one actual ray for each admissible
prime at the first phase-3 merge. Compare the two forced internal lifts of
tau under transport, accounting for possibly singular later charts.

Latest weekly handoff: [13 November literature checkpoint](results/2026-11-06-literature-review.md#13-november-2026-checkpoint).
No usable new or revised result was located. Lai–Sprang's odd-characteristic
lower bound and Hofer's conditional method still supply no uniform accepting
selector or characteristic-two construction. Keep the reachable-family selector
priority below and preserve the recorded binary-input retirements.

The [19 November Lean result](results/2026-11-19-odd-dilation-lean.md) verifies
the unweighted odd-dilation obstruction for its infinite F_2 support stream:
all-scale exact first indices, polynomial products and unbounded defects,
assuming only ell>2, N>1 and ell|N. Root-sum identification and field-extension
transport remain ordinary. This is verification/infrastructure progress;
neither substantive target changed. Do not continue formal packaging of this
retired family. A replacement needs a motivated seed escaping the proved
binomial-dilation cancellation before searching, or return to actual-ray
moving-covector compatibility.

The [18 November odd-dilation obstruction](results/2026-11-18-odd-dilation-obstruction.md)
retires the direct **unweighted** odd-prime analogue of Lai–Sprang's root sum
in characteristic two, for every odd prime ell and N=ell^r, r>=1. At scale
L=ell^a, R=1+t^(NL), m=L has exact j=(ell-1)NL and unbounded defect
(ell-2)NL. This is an ordinary proof of a negative construction screen;
the streams are transcendental over F_2(t), so quadratic exclusion did not
already settle them. No main-frontier resolution, odd sharpness result,
Lean theorem or novelty claim follows. Changing ell, root order or splitting
field cannot rescue this family. Before searching a weighted or different-
numerator variant, motivate how it avoids the proved unit-part cancellation
and test its binomial-multiple dilation law. No replacement is supplied;
the actual odd-characteristic moving-covector compatibility remains open.

Sunday's [bordered reconstruction](results/2026-10-25-sunday-integration.md)
recovers all eight relations from four adjacent squares, including singular
blocks. Monday's [target preimage](results/2026-10-26-terminal-target-preimage.md)
now strips every even-shift event exactly to an odd-shift representative and
isolates the remaining affine compatibility class. One full parity subsystem
plus the old norm congruence is insufficient, with an explicit F_5 example.
These are ordinary mathematical increments on auxiliary structure; both
substantive targets remain open. The [28 October finite obstruction](results/2026-10-28-compatibility-affine-obstruction.md)
rules out a fixed proper affine subspace for compatibility differences even
at fixed phase, capped size, size parity and next digit. Next derive transport
with state-dependent relation data, preserving actual adjacent-shift correlations.

The [29 October formalisation](results/2026-10-29-terminal-detection.md) proves
the coefficient-row Proposition 2.3, the actual no-invisible-vector lemma and
the missing accepted-target-to-exact-certificate/product implication. These are
verification/infrastructure progress on known mathematics. Uniform acceptance
is still open; this does not justify more generic affine packaging or witnesses.

The [30 October collision](results/2026-10-30-compatibility-profile-obstruction.md)
settles Wednesday's previously inconclusive complete target-slice profile closure
question: T(62,8),T(126,8) over F_5 have equal full profiles, including all
homogeneous directions and exact k, but digit (1,1) separates the profiles.
No nonlinear update of that profile alone can close the recurrence. This does
not establish terminal language inequivalence or refute compression restricted
to feasible/singleton profiles. Next identify the transverse forcing/output
response lost by empty target slices, using this fixed collision.

The [31 October formalisation](results/2026-10-31-even-shift.md) proves exact
even-shift stripping and odd-size rejection on actual boundary targets, excludes
shift zero and reduces every terminal event to an odd-shift representative.
It includes empty blocks and r=1, using the proved nonvanishing inputs.
This is verification/infrastructure progress on the 26 October argument, not a
new accepting path. Reuse it; the next substantive step remains the transverse
forcing/output response lost by the fixed collision's empty target slices.

The [1 November integration](results/2026-11-01-sunday-integration.md) sharpens
that diagnosis: the pair agrees on seven **full** relations. The omitted B11
is never queried by any next first-square channel. Its common tall/wide
rectangles leave a scalar line in a two-dimensional quotient undetermined;
the actual pair realizes two values and shared digit (1,1) exposes them.
First-three-square, first-seven-relation and complete one-step first-square
response closure are refuted. Varying targets in the same channels cannot
repair this obstruction. Retain the line, not just its bordering rectangles.
The primitive-forcing all-eight restriction had no collision on the existing
52/37 prescribed inputs; its closure is inconclusive. No larger box follows.
This is mathematical progress on auxiliary structure. The week's formal work
is verification of useful existing arguments; neither substantive outcome changed.

The [2 November transport lemma](results/2026-11-02-odd-corner-transport.md)
settles the next B01 response: with F=B01 and the missing corner's borders
L,W fixed, the odd digit induces a projective isomorphism W/L -> W'/L'.
Actual wide/tall parents prove rank two uniformly, including empty/singular
blocks and r=1. In the fixed F_5 chart its matrix is [[2,1],[1,1]], and the
second actual input maps to infinity. Retain that chart pole. This is ordinary
mathematical structure with an independent exact certificate, not a uniform
accepting path, Lean theorem or characteristic-two advance. Next analyze the
remaining large square's simultaneous dependence on two copies of the same line.

The [3 November formalisation](results/2026-11-03-bordered-reconstruction.md)
proves actual adjacent-square distinctness, wide=sum and tall=intersection
directly from the proved no-invisible-vector theorem, including empty/singular
blocks and r=1. Four actual squares determine the complete eight-relation tuple.
The constructive proof needs no dimension assumptions. This verifies a prerequisite
of the current projective transport; dimensions and the isomorphism remain outside
Lean. It supplies no accepting path and is verification/infrastructure progress.
Do not repeat reconstruction or substitute generic bridges for the simultaneous
large-square dependence question.

The [4 November simultaneous transport](results/2026-11-04-simultaneous-corner.md)
now settles that question: the same missing line in both children gives a
nonsingular conic of two-planes in a four-dimensional quotient. A short-window
binomial lemma at even shift proves injectivity of the two-column-wider parent;
both quotient maps have rank four for every odd prime, including empty/singular
blocks and r=1. No extra datum or exceptional parameter occurs in this response.
Different lines share only the (N-2)-dimensional output core, ruling out another
line pencil. This is ordinary mathematical structure with independent finite
rank/preimage checks, not a Lean theorem, acceptance invariant or main-target
advance. Next combine both transport laws along jointly realized paths; do not
repeat the pencil checks or replace acceptance by generic bridge formalisation.

The [5 November Lean proof](results/2026-11-05-even-short-window.md) verifies
the specific short-window premise of that conic argument: at even shift,
an X^N-1 multiple of degree<=2q+1 with 2q zero rows is zero. The actual
2q-by-(2q+2) Hankel/evaluation stack is therefore injective, including empty
and singular blocks and r=1. A checked extra-column counterexample retains
the exact budget. This is verification/infrastructure progress; the conic's
dimension/isomorphism proof remains ordinary and no accepting path is supplied.
The next substantive task remains combining both laws along jointly realized
paths. Do not repeat this prerequisite or replace that task with routine
quotient packaging, a new search box or more attainment instances.

The [6 November selector](results/2026-11-06-corner-terminal-selector.md)
now combines those laws along a shared actual path. The fixed F_5 pair's
terminal languages differ: (1,1),(0,1),(0,1),(0,0),(1,0) sends them to
T(2001,284) accepting and T(4049,284) rejecting. Original-coefficient primal
and dual certificates verify both outputs. An exact nine-port response and
polynomial Bezout identity select only [0:1], over every F_5 extension; the
actual input parameters are 0 and 4. Terminal-only identification of this
seven-relation pair is therefore also refuted. This is mathematical progress
on auxiliary acceptance structure, not a minimality theorem, uniform sharpness,
new prime decision, Lean theorem or characteristic-two advance. Next seek a
state-dependent selector on a reachable family which forces a compatible
accepting parameter uniformly in the prime. More suffixes for this fixed pair
or isolated witnesses cannot supply that argument.

The [8 November dyadic-family lemma](results/2026-11-08-dyadic-corner-family.md)
now supplies an actual correlated family uniformly in the odd prime:
T(2^a-2,2N), a>=2r+2, fixes seven full relations and has exactly two distinct
corner lines. The full state stabilizes for a>=2r+3. The endpoint coefficient
parametrizes the complete algebraic pencil, but this ray reaches only its two
signed members. Increasing the exponent cannot select an arbitrary parameter.
This is ordinary mathematical progress on auxiliary reachable structure, not
uniform acceptance, a new prime, characteristic-two progress or a Lean theorem.
Next seek a criterion meeting one of those two actual lines uniformly in p,
or identify a structural obstruction requiring a different shift/size family.

The [9 November specialization obstruction](results/2026-11-09-selector-specialization.md)
rules out extending the existing five-digit F_5 selector uniformly: already
for N=4, it accepts T(2^a-2,8), a>=6, iff p=5 and a=6. Exact integer
annihilators pair with the target as 5 and 1 for the two ray representatives;
the previous stabilization lemma supplies the all-exponent conclusion. This
is an all-prime obstruction for this one word, not a sampled-prime failure,
an obstruction to other words, uniform sharpness or characteristic-two progress.
Next derive a different or prime-dependent accepting criterion on the two
reachable lines, or change the shift/size family. Do not repeat this word,
extend the stabilized exponent, or enumerate more fixed-pair suffixes as a
substitute for a uniform mechanism.

The [10 November Lean proof](results/2026-11-10-dyadic-ray-lean.md) verifies
that actual dyadic input reduction: raw coefficient windows and their endpoint,
seven full relations from the first exponent, full stored-state stabilization
from the next, and at most two states along the entire ray. Shared continuation
equality includes phase and size. It covers the usual r=1 case and the smallest
size, with no prime premise for the identities. Distinct corner lines and the
pencil remain ordinary. This is verification/infrastructure progress, not a
transport recurrence or accepting word. Do not repeat this reduction; next
research still needs the prime-dependent mechanism and sufficient simultaneous
target compatibility, or a different reachable family.

The [15 November integration](results/2026-11-15-fraction-free-integration.md)
gives a division-free integral propagation law for the full `(1,1)^m` tuple
on the two canonical N=4 inputs. Its 56-coordinate terminal residual is a
necessary-and-sufficient test in every admissible characteristic, with no
specialization lost to a rational pivot. This is verification/infrastructure,
not an accepting length or an all-length obstruction. The three old lengths
remain validation controls only. Next motivate a structural identity for that
full residual under the fixed phase-3 map, or change the reachable family;
do not expand lengths, retry Smith elimination or formalize generic exterior
packaging in place of a mathematical invariant. The week's selector obstruction
changed the available mechanism; neither substantive target changed.

The [16 November obstruction](results/2026-11-16-linear-invariant-obstruction.md)
retires a concrete candidate invariant for that law. Two exact transverse-pair
determinants have gcd 18: for every admissible N=4 prime, any fixed linear
first-square envelope containing both repeated-block rays from their first
phase-3 step is the whole boundary space. Even prime-dependent common linear
constraints therefore cannot exclude the target. This is mathematical progress
on an auxiliary obstruction, not acceptance, all-length rejection or either
substantive target. Moving covectors, coupled/nonlinear identities, a single-ray
choice and later-tail invariants remain open. Another repeated-block attempt
needs a specific moving dual transport rule with controlled target pairing or
a motivated nonlinear identity; otherwise change the reachable family. Do not
expand lengths or formalize the determinant calculation to fill another run.

The [17 November moving-dual attempt](RESEARCH_LOG.md#2026-11-17-tuesday-australiasydney-moving-dual-attempt-did-not-close)
obtained no useful increment. Dual pullback gives a target-pairing average only
after two full internal-cancellation equations are solved. Existing accepted
controls have two rejecting children, including r=1; child rejection and
nonzero separate pairings do not supply a compatible moving covector.
Do not formalise this generic rule as a substitute for constructing such a
choice on the actual rays, or selecting a different motivated reachable family.

The 17–18 October work refutes the auxiliary upper bound at six primes.
The characteristic-two frontier has not advanced. Judge the next work against
the following outcomes, preserving that distinction:

1. A structural lemma towards proving or refuting j-d<=N for all degrees and
   shifts in the Lai–Sprang stream, for r>=2. **Settled 17 October: refuted.**
   The bound fails at p=5, 13, 29, 37, 53, 61 (all Lean), where Delta_p=2N.
   The successor question is whether Delta_p=2N for every odd prime.
2. A characteristic-two construction or stronger intermediate statement whose
   behaviour is not already explained by the primary literature.

Before implementing an experiment or formal lemma, state the exact question,
the unresolved step, and which possible outcomes would change the next decision.
A failed hypothesis is useful when it rules out a meaningful approach or exposes
structure. More examples of attainment, larger routine boxes, certificate exports
and generic tooling are not sufficient research outcomes by themselves.

Make a bounded serious attempt; there is no daily artifact or commit quota.
If it yields no useful increment, record the obstacle and inconclusive attempts
briefly and report that explicitly. Do not invent maintenance work to fill the
run. Distinguish mathematical progress, verification/infrastructure progress and
no useful increment in the daily account. On Sundays, assess these separately
and redirect work that repeatedly yields only infrastructure or maintenance.

The existing degree-zero and three-term positive-degree families attain N;
neither supported the now-refuted universal N upper bound. Further scale checks
of these families are unnecessary.
The three retired binary baselines remain regression inputs only.

## Keeping the proof catalogue current

When completing a meaningful Lean milestone, update theorem-catalogue.yaml,
THEOREMS.md and formalization.yaml with its exact hypotheses, declaration names,
verified proof commit and audit evidence. Keep ordinary proofs and open targets
outside the proved-theorem list. A DOI covers only the source frozen in that
release. Catalogue updates support research reporting; they are not themselves
mathematical progress or a daily work quota.

The Palomar comparison package is in PALOMAR.md. Challenge/Solution modules
and Comparator configuration are prepared, and the sandboxed Linux comparison
passed with Lean, NanoDa and con-ron at the recorded immutable snapshot.
Palomar intake and its own mechanical/editorial review remain pending. The source is already
licensed Apache-2.0 with mathematical attribution and AI-use disclosure. Do not
claim registry verification or registration before those steps actually succeed.

User publication criterion (7 October): pursue submission for a first proof or
first formalisation, not verification alone. The [prior-formalisation search](results/2026-10-07-prior-formalisation-search.md)
found no earlier public Lean version of the specific Lai–Sprang components;
priority remains unestablished. Keep submission on hold and retain this scoped
finding rather than promoting it to a firstness claim.

## Next computation

- The universal auxiliary N-bound is retired: it is false at p=5,13,29,37,53,61
  and (19 October, computer-verified, N=8) at p=41. The first six are
  kernel-checked; their least original degrees are 44,316,1316,4548,4524,8344
  by computer-assisted all-shift covers. Sunday's
  independent small recheck confirms the p=5 threshold. See
  [the sharpness report](results/2026-10-17-lai-sprang-sharpness.md) and
  [the weekly integration](results/2026-10-18-sunday-integration.md).
- Successor question: is Delta_p=2N for every odd prime? The r=1 family is
  already settled; six N=4 primes and p=41 (N=8) attain 2N. No other N>=8
  prime is decided. Do not obtain more isolated witnesses merely to extend the
  list; the next brute-force case (p=73) would cost about 100 p=41 runs.
- The requested bounded-state recurrence is now proved ordinarily: retain
  forcing and evaluations at all N-th roots, a relation in F_p^(2N). Its
  parity merge uses 3N variables; Proposition 2.3 excludes invisible kernels.
  Terminal existence is the target (0,e_1). Primitive-root-only moments lose
  the known p=5 witness and are rejected. See
  [the 19 October proof](results/2026-10-19-boundary-relation.md).
- The correlated tuple is now closed: eight relations at two shifts and
  four adjacent row/column sizes, plus q mod N and min(k,N). Four binary
  transitions preserve simultaneous realizability. Terminal events are
  binary-recognizable, giving fixed-prime decidability in principle. See
  [the 21 October ordinary proof](results/2026-10-21-correlated-state.md).
  No reachable graph has been enumerated; the crude finite bound is enormous.
- **23 October compression obstruction:** T(31,4) and T(63,4) over F_5
  have the same phase, size and square relation (also next-shift square),
  but the common digit word (0,1),(0,0),(1,0) has opposite terminal outputs.
  Square-only and adjacent-shift-square-only compression are retired; even
  exact k cannot repair this collision. See
  [the verified obstruction](results/2026-10-23-square-state-obstruction.md).
- **25 October reconstruction:** at each shift, the wide rectangle is the sum
  of the adjacent square relations, and the tall rectangle is their intersection.
  The squares are distinct: equality would give an invisible vector. The proof
  includes singular/empty blocks and r=1, using the existing ordinary
  Proposition 2.3 input. Four squares therefore recover the exact eight-relation
  state and all terminal continuations. See
  [the proof and exact checks](results/2026-10-25-sunday-integration.md).
- **26 October target preimage:** the two child equations use only N primitive
  variables and have at most one joint solution. If their affine slices are
  a_i+K_i, the exact obstruction is [a_1-a_0] modulo K_0+K_1, with K_0 cap K_1=0.
  A(2q,2k)=A(q,k), while A(2q,2k+1) is false, including r=1. Thus all events
  reduce canonically to odd shift. See
  [the proof, branch table and failed criterion](results/2026-10-26-terminal-target-preimage.md).
  Both local slices can be feasible and their candidates disagree; over F_5 at
  M=313,n=12, one entire original parity subsystem plus the full norm congruence
  still fails the other subsystem. Retire that sufficiency hypothesis.
- **28 October affine obstruction:** five actual F_5 singleton-slice differences
  at phase 3, capped size 4, even k and next digit (1,1) affinely span F_5^4.
  Their augmented determinant is 1, independently certified by ten explicit
  original-root-sum system inverses. Retire a fixed proper affine locus depending
  only on these labels; state-dependent/nonlinear constraints remain possible.
  Its full-profile closure test was inconclusive at that date: the bounded
  existing-path comparison found collisions only at k=0; 30 October below
  settles closure at saturated size. See
  [proof, exact inputs and limits](results/2026-10-28-compatibility-affine-obstruction.md).
- **30 October profile obstruction:** actual T(62,8),T(126,8) over F_5 have
  identical complete local affine slices and homogeneous directions for all
  four next digits, with equal phase, exact k and current rejection. Digit
  (1,1) gives different profiles. The fixed original-coefficient primal/dual
  certificate refutes deterministic profile closure, including nonlinear
  updates; it does not distinguish the two terminal languages. See
  [the proof and limits](results/2026-10-30-compatibility-profile-obstruction.md).
- **1 November missing-corner obstruction:** T(62,8),T(126,8) agree on
  the first seven full relations, including both far-corner rectangles; only
  B11 differs. In the common W/L quotient its lines have parameters 0 and 4
  in the chosen chart. Shared (1,1) changes B01 at T(125,17),T(253,17).
  Every next first square initially agrees, but shared (1,1),(1,1) separates
  the full first squares at T(251,35),T(507,35), both still rejecting the
  terminal target. Thus no deterministic update exists for those specific
  three-square/seven-relation/all-one-step-response profiles. This is not
  terminal-language inequivalence or minimality of four squares. See
  [the proof and original-coefficient certificates](results/2026-11-01-sunday-integration.md).
- **2 November odd-corner transport:** the next B01 response is a projective
  isomorphism for all admissible primes and sizes, by actual wide/tall parent
  identification. The fixed F_5 map (2lambda+1)/(lambda+1) has determinant 1;
  the second actual input is its pole. No rank drop occurs in this channel.
  See [proof and exact checks](results/2026-11-02-odd-corner-transport.md).
- **4 November simultaneous transport:** the remaining odd-digit large square
  follows a nonsingular conic, with homogeneous coordinates
  [s^2:0:s*t:-s*t:0:t^2] in the derived rank-four quotient. An even-shift
  short-window lemma proves the stronger required injectivity. No added datum,
  parameter collision or singular projection occurs; it is not another line
  pencil. See [proof and checks](results/2026-11-04-simultaneous-corner.md).
- **6 November terminal separation:** the same seven-relation pair now has a
  certified shared suffix with opposite terminal outputs. Its projective
  response followed by a conic admits an exact selector [0:1], over every F_5
  extension, by a nine-port affine response and two-minor Bezout identity.
  This refutes terminal-only identification of the pair, not every smaller
  recognizer or feasibility-restricted compression. See
  [the proof and original-coefficient checks](results/2026-11-06-corner-terminal-selector.md).
- Next bounded structural attempt: derive a state-dependent selector/transport
  relation on a jointly reachable family, sufficient to force a compatible
  odd-shift accepting parameter uniformly in the odd prime. The canonical
  T(2^a-2,2N) family now has an exact two-point corner range (-1,+1), followed
  by full-state stabilization. Seek a selector meeting that range, or an
  obstruction requiring another reachable family; do not try to sweep the
  whole pencil by increasing this exponent. Preserve homogeneous
  parameters and actual border correlations; abstract completions need not be
  reachable. Both transport laws and this fixed pair's terminal inequivalence
  are settled. More fixed-pair suffixes, generic bridges, isolated witnesses or
  larger search boxes cannot replace the remaining reachable-parameter argument.
  Primitive-forcing restrictions and feasible-only profiles remain open,
  not supported by the absence of collisions in a bounded sample. Keep actual
  path correlations; no whole graph, new attainment box or generic packaging.
- Next formal work should implement an explicit step of the substantive
  prime-dependent transport argument once derived. The proposed four-branch
  first-square table/independence-from-B11 and quotient parameterization remain
  deferred unless that argument needs them. DyadicRay now verifies the actual
  input stabilization; do not repeat it or export more fixed instances.
  Repeated bridges cannot replace the remaining acceptance question.
- The degree-H two-residue localization and earlier cutoffs remain true.
  Closing its residual offsets would not decide the all-degree sharpness
  question; defer the remaining boundary bookkeeping unless the new recurrence
  needs it. The proposed all-degree dyadic-gcd obstruction is retired because
  the p=5 witness has maximal-minor gcd 5.
- Number wall (19 October): the ring-buffer engine (35x, identical output to
  search/number_wall_ref.c) found the p=41 witness at e=1,916,335, M=618,117.
  Its least degree is open (65,528<=e<=1,916,335). Below its first 20,000 rows
  the p=41 wall matches the random-wall density (q-1)^3/((q+1)q^(g+2)) for
  window sides 1-5. That supports the random model at depth but is not a
  proof. A structural explanation (an automaton for the wall modulo p, or a
  construction of side-N windows) remains the route to all primes. No further
  hours-long whole-machine run without explicit approval. Verifying the p=41
  witness in Lean would need a new certificate method (about 3.7*10^12
  terminal products).
- Keep characteristic two as the remaining finite-field main-conjecture
  frontier in the 24 October weekly primary-source review. Before selecting any
  new candidate, exclude rational/quadratic generating series and known
  unbounded-window constructions. Thue–Morse, regular paperfolding and
  overlapping-11 Rudin–Shapiro stay retired; no further scale expansion.
- Degree-zero attainment and the r>=3 three-term family are complete ordinary
  arguments; the r=2 extension of that family fails. Retain r=1 as a control.
  These results do not support the refuted N-bound.
- Garrett–Robertson Conjecture 1.8 has a printed exponent inconsistent with
  the established F_3 deficiency. The proposed 2^(n+1) correction remains an
  interpretation, not an author-confirmed correction or a refutation of intent.

## Next formalisation

All six refutations are kernel-checked (Sharpness, ReverseLift,
FastCertificate and the separate SharpnessCertificates target). The existing
cutoffs and sparse-divisor obstruction remain valid, but no longer form a
proof path to the universal N-bound.

The 20 October formalisation completes the algebraic recurrence: all-root
coordinates, odd-block factorisation, squaring transport, both parity merges,
and exact natural-index reindexing. It includes empty/unequal blocks and r=1.
Do not repeat this bridge. The 29 October BinomialNonvanishing/TerminalDetection
modules now prove coefficient-row Proposition 2.3, no invisible kernels and the
accepted-target-to-exact-certificate/product implication. Dimension results and
uniform target existence remain outside Lean.

The 22 October CorrelatedState proof now formalises the eight-relation tuple's
exact digit transitions, phase/saturation updates, word induction and converse
binary encoding. Reachable states are exactly actual tuples; the state type is
finite, and the infinite named stream supplies all recurrence hypotheses.
This is verification/infrastructure progress, not a new mathematical increment.
The terminal interpretation, executable enumeration and sharper cardinal bound
remain outside this theorem. See [the scope](results/2026-10-22-correlated-state-lean.md).
Next formal work should follow the compression/accepting-path evidence from the
next substantive computation; do not repeat closure or digit bookkeeping.
The coefficient-row Proposition 2.3 is proved by strict degree descent on
29 October; do not repeat it or replace it by an assumed input.

**24 October: the uniform reverse lift is complete.** TerminalLift.lean proves
odd-row annihilation for X^(N/2)+1 multiples and, for F_1 multiples, at every
dyadic intermediate scale. Its all-row identity includes scales 1 through N,
zero rows/polynomials and r=1. Exact certificates transport both endpoints and
the first nonzero row; a terminal exact certificate j=deg S+2 gives the actual
polynomial product 2^(-2N), uniformly in the prime. No per-instance odd-row
residues or Proposition 2.3 assumption enters the new proof. See
[the precise scope and checks](results/2026-10-24-terminal-lift.md).
This is verification/infrastructure progress on the 5 October ordinary result,
not new sharpness mathematics. Do not repeat the lift or export more instances.

The 25 October bordered reconstruction is now kernel-checked in
BorderedRelation.lean (3 November), supplying the actual borders used by the
2 November projective transport. Generic reconstruction assumes wide stacked
injectivity; the actual stream theorem discharges it using proved Proposition 2.3.
The constructive sum proof avoids dimension assumptions. Four actual squares
determine all eight predicates. No dimension or projective-isomorphism theorem
is claimed. Do not repeat this reconstruction.
The reduced one-digit acceptance criterion is now proved ordinarily on 26 October;
next substantive work is its remaining odd-shift compatibility class above.
Further formal work should serve that question rather than repeat state closure.
The generic affine-intersection obstruction and target-specialized merge are
now kernel-checked in TargetPreimage.lean (27 October), including the actual
named-stream target criterion. Do not repeat them. Concrete affine-slice
packaging, normalized-forcing simplification and dimension counts remain outside
Lean and should be undertaken only when the substantive accepting-path argument
needs them. Exact even-shift stripping, odd-size rejection and odd-shift
existence reduction are now formalised in EvenShift.lean (31 October), including
shift zero, empty sizes and r=1. Do not repeat this reduction. It uses the
coefficient-row Proposition 2.3 and D+2 nonvanishing proved on 29 October.
The separate bridge from a nonempty boundary target (0,e_1) to an
endpoint-admissible exact terminal certificate and actual product is completed
on 29 October, using the proved coefficient-row Proposition 2.3. It includes
exact degree and constant-endpoint conclusions; do not repeat the bridge.
The no-invisible-vector input is also proved for rows>=columns-1. The bordered
sum/intersection theorem is now proved; dimensions remain unformalised.
Choose further work only when a substantive accepting-path argument needs it.

Defer the antiperiodic convolution bridge, further boundary bookkeeping,
composition-to-P formalisation, large certificate exports and retired binary
examples unless a chosen substantive argument needs them. Do not repeat the
completed descent, terminal cutoff, sparse-divisor or product bridges.

## Completed on 2026-11-03 (Tuesday formalisation)

- BorderedRelation.lean proves a nonzero border-defect solution, unique wide
  preimages, adjacent-square distinctness, wide=sum and tall=intersection.
  The actual infinite-stream theorem discharges stacked injectivity from the
  existing proved coefficient-row Proposition 2.3; no matrix inverse or dimension
  premise is used. Four jointly realized squares determine all eight predicates.
- Nine headline declarations and four named regression audits use standard axioms
  only; the default build and three unchanged focused tests pass. Empty/r=1,
  singular actual Hankel, separate F_5 and zero-stream negative controls included.
  Scope and exact evidence: results/2026-11-03-bordered-reconstruction.md.
- Verification/infrastructure progress on an essential current transport
  prerequisite. No new sharpness decision, accepting path or characteristic-two
  result. Next substantive work remains simultaneous dependence of the remaining
  large square on the same missing B11 line in both children.

## Completed on 2026-10-31 (Saturday formalisation)

- Proved geometric factor propagation into both parity children at even shifts
  with exact terminal row budgets, including the single-root r=1 case.
- Proved A(2m,2n) iff A(m,n), no odd-size even-shift events, no shift-zero
  events, and an odd-shift representative with the same dyadic factor in size.
  Polynomial existence is equivalent to actual normalized boundary membership.
- Verification/infrastructure progress on the 26 October ordinary argument;
  uniform accepting words and characteristic two remain open. Full build,
  standard-only axiom audit and unchanged focused target regressions pass.
  Exact statements, evidence and limits: results/2026-10-31-even-shift.md.
- Next substantive work remains transverse response data for the fixed profile
  collision. No repeated stripping, generic packaging or witness expansion.

## Completed on 2026-10-29 (Thursday formalisation)

- Proved coefficient-row Proposition 2.3: a nonzero X^N-1 multiple has a nonzero
  row by its degree at every shift. Strict degree descent reuses existing parity,
  finite-moment, nonsquare and leading-child lemmas, including r=1.
- Actual nonempty square target membership now yields exact degree, both nonzero
  endpoints and an exact terminal certificate; the existing lift then gives the
  actual polynomial product 2^(-2N). No target existence or nonvanishing theorem
  is assumed. No-invisible vectors are also proved for rows>=columns-1, without
  requiring Hankel invertibility.
- Classification: verification/infrastructure progress on known mathematics.
  Default build, 14-declaration standard-axiom audit, raw F_3/singular controls,
  three focused tests and 800 existing prescribed target comparisons pass.
  No new prime, uniform accepting word, characteristic-two advance or novelty
  claim. Next: substantive state-dependent/nonlinear compatibility structure;
  no repeat of generic packaging, completed bridges or witness exports.

## Completed on 2026-10-28 (Wednesday structural computation)

- Refuted a fixed proper affine-subspace constraint on actual compatibility
  differences. Five F_5 states have the same phase/capped size/size parity/digit
  labels, singleton child slices and augmented discrepancy determinant 1.
  Two arise from a shared digit on existing path prefixes; no witness box grew.
- Ten direct original-root-sum parity systems have certified two-sided inverses;
  readback needs no elimination, state recurrence or Proposition 2.3 assumption.
  Exact finite proof, not Lean. Twenty-two focused tests pass, including saved
  inverse corruption controls and existing r=1/p=13 regressions; last index 336.
- Classification: mathematical progress through a failed affine reduction.
  No new prime, uniform accepting word, characteristic-two result or novelty
  claim. Full-slice profile closure remains inconclusive on the bounded inputs.
  Next retain state-dependent relation data or seek nonlinear structure; no
  routine formal packaging is justified by this negative result alone.

## Completed on 2026-10-27 (Tuesday formalisation)

- Kernel-checked target output reduction to two primitive parts, both parity
  orientations, all four paired-digit branches and actual infinite named-stream
  target membership. Complete root data discharge nonzero/negation/squaring
  hypotheses; empty blocks and r=1 are retained.
- Proved the generic affine sum-quotient criterion, representative independence
  and uniqueness with an explicit trivial-direction-intersection hypothesis.
  Actual child predicates are not yet packaged as affine subspaces in Lean;
  no-invisible-vector, Proposition 2.3 and the exact-certificate bridge stay open.
- Classification: verification/infrastructure progress on Monday's ordinary
  argument. Default build, 12 standard-axiom audits, three focused tests and
  800 prescribed original-root-sum target comparisons pass. No new prime,
  uniform accepting word, characteristic-two advance or novelty claim.
- Next substantive computation remains the compatibility class under a shared
  prefix digit on actual adjacent-shift states. The reduced target and generic
  quotient bridge now exist; do not repeat them or the terminal lift. Choose
  further formal work from a useful invariant/collision, rather than packaging
  generic affine spaces as an automatic next task. See the dated report.

## Completed on 2026-10-26

- Proved exact terminal acceptance recursion A(2q,2k)=A(q,k), and no event at
  (2q,2k+1), including r=1. Every event has a canonical odd-shift representative;
  the normalized synchronized lift is (1+X)T(X^2)/2. This is distinct from the
  previously formalized reverse lift T(X^N).
- Derived the four target-preimage branches in N primitive variables and the
  affine quotient compatibility obstruction, with uniqueness from no invisible
  vectors. Explicit endpoint-admissible F_5 polynomial satisfies one complete
  original parity subsystem and the full old norm congruence, yet coupling fails.
  Retired one-parity-plus-norm sufficiency; individual child feasibility also fails.
- Exact prescribed checks compare 800 targets with independent original-root-sum
  matrices; existing accepting/rejecting paths and the p=41 odd-size branch pass.
  All 18 focused tests pass. Ordinary mathematics, not a Lean theorem, new prime,
  uniform accepting path or characteristic-two advance. See the dated report.

## Completed on 2026-10-25 (Sunday integration)

- Proved ordinary reconstruction: adjacent squares are distinct; their sum is
  the wide rectangle and their intersection the tall rectangle. Four squares
  recover all eight components, including singular blocks, empty blocks and r=1.
- Exact original-root-sum checks cover 8,000 component comparisons in five
  fields, with 233 singular parent square blocks and 56 doubly singular pairs;
  independent affine solving checks 88 rectangle basis preimages. Twenty-six
  focused tests and the existing compression/lift checks pass.
- Classification: mathematical progress on auxiliary structure; no new prime,
  uniform terminal existence, characteristic-two result, Lean theorem or novelty
  claim. The week's recurrence/compression mathematics and formal verification
  are assessed separately in the dated integration report. Weekly literature
  findings are now present and were read; retired hypotheses remain retired.
- Next: the one-digit terminal preimage and its free primitive-root moments;
  reuse the completed lift and avoid more routine certificates or larger boxes.

## Completed on 2026-10-21 (Wednesday computation)

- Proved correlated eight-relation closure under paired binary digits for
  all odd primes, including zero shift and empty/unequal blocks.
- Proved binary recognition and fixed-prime decidability of terminal
  sharpness events; no full reachable graph or new prime was computed.
- Exact root-sum transition checks, independent p=5 affine reconstruction,
  p=13 and r=1 controls, and existing boundary regressions pass.
- Classification: mathematical progress (ordinary structural lemma), not
  Lean verification, characteristic-two progress or established novelty.

## Completed on 2026-10-20 (Tuesday formalisation)

- Proved the algebraic boundary recurrence in Lean, including all N-th roots,
  both parity orientations, squaring fibres, exact endpoints and empty blocks.
- Reused the named stream/root identities and stable Lean/mathlib 4.35.0.
  Default build, dedicated axiom audit and existing focused regressions pass.
- Classification: verification/infrastructure progress on the 19 October proof;
  no new mathematical result, prime decision or characteristic-two advance.
- Retained the newly fetched p=41 result as computer-verified, not Lean-checked.
  Next substantive work is correlated reachability, not another witness export.

## Completed on 2026-10-19 (Monday computation)

- Proved the 2N-coordinate root-evaluation relation and 3N-variable parity
  merge for all admissible odd primes and all nearly square Hankel sizes.
  Proved injectivity, exact state dimension, and the fixed terminal target.
- Exact checks against independent root sums and affine reconstruction pass,
  including existing p=5/p=13 witnesses, r=1 and N=8 boundary representatives.
  No additional witness search, Lean change or expanded wall computation.
- Classification: mathematical progress (ordinary structural lemma); no new
  prime decided, no reachable-state classification, no characteristic-two
  advance and no established publication novelty.

## Completed on 2026-10-18 (Sunday integration)

- Reconciled the week's boundary work with the subsequent six sharpness
  refutations; independently rechecked the p=5 all-shift threshold and actual
  rational-definition witness. Older degree cutoffs remain consistent.
- Corrected the unsupported inference from automaticity to independent
  random trials, and retired obsolete active proof/search directions.
- Classification: verification/infrastructure progress and roadmap maintenance;
  no new mathematical theorem, new prime or characteristic-two advance today.
  The week's substantive progress is the previously proved refutation.

## Completed on 2026-10-17 (Saturday computation and formalisation)

- Continued-fraction reformulation of the terminal problem; complete covers
  by two independent scanners (Python Berlekamp–Massey, C Euclid). Terminal
  witnesses at p=5,13,29,37,53 lift to defect exactly 2N; least degrees found.
- Lean: oddCoreFuel, laiSprangFast and the kernel-checked p=5 certificates,
  polynomial product 2^-8 and failure of the 2^-4 bound.
- Lai–Sprang Theorem 1.2 is sharp for these five characteristics (all P).
- Classification: mathematical progress (refutes the auxiliary hypothesis and
  selects the 2N branch for five primes). p=61, N>=8 and characteristic two
  remain open.

## Completed on 2026-10-16 (Friday computation)

- Ordinary uniform proof localizes degree-H odd terminal failures to two
  residues modulo NH for every N>=8, using three exact row arguments.
- The first-strip obstruction reduces to a sparse divisor of x^N+1 and
  contradicts its reflection product's x^6 coefficient in odd characteristic.
- Classification: mathematical progress on the auxiliary bound. No new
  all-shift cutoff, all-degree result, characteristic-two advance or Lean proof.
  Next address the two remaining offsets with actual original-row information.

## Completed on 2026-10-15 (Thursday formalisation)

- Proved actual-stream support gaps, available pivots and original-row terminal
  nonvanishing for every nonzero quotient of degree <N/2 at every shift.
- Composed the proved terminal base with existing descent to formalise
  d<N(3N/2-1), including zero shift and zero constant coefficients.
- Classification: verification/infrastructure progress on existing mathematics.
  No all-degree, characteristic-two or stronger mathematical cutoff result.
  Next computation remains exceptional odd-shift multi-pivot elimination.

## Completed on 2026-10-14 (Wednesday computation)

- Proved the uniform dyadic-gap minor lemma over the normalized integer stream.
  It recovers low-degree exclusion without a characteristic relation and
  confines degree-H terminal failures to two classes of floor((M+H)/N) mod H.
- An actual N=8 stream disproves completeness of the single-gap triangular
  method. Next retain multiple dyadic tails in the exceptional odd-shift strips.
- Classification: mathematical progress on the auxiliary obstruction. No new
  all-shift cutoff, all-degree result, characteristic-two advance or Lean theorem.

## Completed on 2026-10-13 (Tuesday formalisation)

- Kernel-checked full factor-aware descent, including odd-filter cancellation,
  the nonzero degree-q child at shift n+epsilon*delta, and F_s identity.
- Iterated to the uniform all-shift degree cutoff d<N(N-1), in finite
  nonvanishing form. No terminal statement or target bound is assumed.
- Classification: verification/infrastructure progress on existing mathematics.
  The stronger terminal cutoffs, all-degree bound and characteristic two remain
  unresolved formal/substantive work as applicable. Next formal target is the
  low-degree terminal exclusion; no more generic bridges or retired examples.

## Completed on 2026-10-12 (Monday computation)

- Removed the prime restriction from the boundary exclusion at N=4,8,16
  using exact integer maximal-minor gcds and independent formal-series/Fraction
  readback. All primes with r=2,3,4 have the improved all-shift cutoffs.
- Refuted the stronger power-of-two-gcd hypothesis at N=4 with an actual
  modulo-3 kernel; that characteristic is outside the admissible class.
- Classification: mathematical progress. Uniform N, all-degree bound and
  characteristic two remain unresolved; no Lean or publication change.

## Completed on 2026-10-11 (Sunday integration)

- Ordinary complete shift cover plus independently verified exact minors
  excludes quotient degree H over p=5,13,41,17 at every nonnegative shift.
  The respective strict original degree cutoffs rise to 24,24,96,384.
- Weekly lift/low-degree controls reproduce; Python regressions and existing
  pinned Lean build pass. No new Lean theorem or characteristic-two result.
- Classification: field-specific mathematical progress. Next seek a uniform
  row obstruction, not more finite boxes or retired-stream formalisation.

## Completed on 2026-10-10 (Saturday formalisation)

- Kernel-checked canonical parity split, exact parent-window extraction,
  quotient degree bounds and geometric quotient degree/expansion identities.
- The named-stream forced factor now follows from the actual factored parent
  and its vanishing window, without assuming parity rows or degree budgets.
- Classification: verification/infrastructure progress on the existing
  ordinary descent. Child selection/cancellation and iteration remain;
  no all-degree or characteristic-two advance. Next computation is unchanged.

## Completed on 2026-10-09 (Friday computation)

- Ordinary all-shift terminal exclusion for deg V<N/2; original auxiliary
  degree cutoff improves from N(N-1) to N(3N/2-1). The proof uses norm
  degree/order rigidity and an explicit two-row obstruction for monomial V.
- Retained the genuine r=1 failure and a nonmonomial e=N/2 compressed-norm
  boundary example that fails the original rows. Independent root-sum controls
  and Python regressions passed; no Lean or expanded multiplier search.
- Classification: mathematical progress on the auxiliary bound. All-degree
  bound, N-or-2N branch, characteristic two and publication novelty unresolved.
- Next computation: degree-H norm classification with actual parity rows;
  next formalisation remains parent-row extraction on the existing descent path.

## Completed on 2026-10-08 (Thursday formalisation)

- Kernel-checked finite parity windows imply H consecutive root moments with
  support-aware row budgets, including zero polynomials and zero shifts.
- Composed with RootStream and ParityDescent to prove a forced factor for the
  named stream without assuming root enumeration or moment vanishing.
- Classification: verification/infrastructure progress. Parent polynomial split,
  window extraction, child degrees/shifts and iteration remain. The all-degree
  bound and characteristic-two frontier are unchanged; no new mathematics claim.

## Completed on 2026-10-06 (Tuesday formalisation)

- Kernel-checked uniform root existence, distinctness, completeness and the
  named support stream's odd-subsequence formula, including H=1 and u=0.
- Proved the polynomial-filter identity for arbitrary polynomials and shifts,
  without endpoint assumptions or truncation. Only N dividing p-1 is needed.
- Classification: verification/infrastructure progress toward the structural
  cutoff. Full window-to-moments derivation and iterated descent remain open
  formal work; the all-degree bound and characteristic-two frontier unchanged.
- Next formal step: parity splitting, cross-convolution and exact row budgets.
  Next computation remains the original odd-shift terminal rows with C!=0.

## Completed on 2026-10-05 (Monday computation)

- Ordinary reverse-lift identity for all F_1 multiples and scales through N;
  terminal equivalence and the maximum-defect N-or-2N dichotomy.
- Minimum-degree terminal counterexamples localised to odd shifts, C!=0 and
  quotient coprime to t^N+1. The actual original rows remain unresolved.
- Mathematical progress on the auxiliary obstruction; no selected alternative,
  characteristic-two advance, Lean theorem or established novelty. Independent
  root-sum checks and existing Python regressions passed; no expanded search.
- Next formal work still supplies the named-stream/window-to-moment bridge.

## Completed on 2026-10-04 (Sunday integration)

- Ordinary proof of the linked weight identity and one-scalar kernel; full
  moments at even shifts force t^N+1 into the terminal quotient V.
- V=1,m=1 disproves linkage-only recovery of the missing moment for all r>=2;
  its first original stream row H(r-1) is nonzero. The terminal claim remains
  open. Preserve the actual r=1 failure; do not conflate the two examples.
- Mathematical progress this week: three-term proof, degree cutoff, terminal
  obstruction refinement. Verification/infrastructure: Laurent/product bridges
  and moment rigidity; dissemination: v0.1.0 archive. No characteristic-two
  advance and no all-degree bound. Exact small checks and existing Lean/Python
  regressions passed; these checks are not themselves mathematical progress.
- Next formal path remains the named-stream parent-window-to-moment proof,
  enabling the degree cutoff. No further product bridges or attainment searches.

## Completed on 2026-10-03 (Saturday formalisation)

- Kernel-checked the full moment block forcing t^H+1 into both parity quotients,
  and the resulting common factor in both children. Arbitrary starting exponent,
  quotient degrees and constant terms; nonsquareness proved from Fermat's theorem.
- Verified the geometric factor identity and nonvanishing. Generic root enumeration
  remains an explicit hypothesis; the F_5 instantiation discharges it concretely.
- A formal F_5 example shows that H-1 moments alone do not imply the factor. It
  is not a counterexample to the linked terminal statement. Retain the r=1 warning.
- Classification: verification/infrastructure progress on the structural proof path.
  Full descent, all-degree bound and characteristic-two frontier unchanged. Sunday's
  review should focus on the missing terminal relation, not further routine bridges.

## Completed on 2026-10-02 (Friday computation)

- Ordinary factor-aware parity-descent proof: any d+N zero window forces
  t^N+1 dividing R and d>=N(N-1). Thus the auxiliary N-bound is proved for
  every shift below that degree threshold. Not Lean or an all-degree result.
- The factors F_s and surplus s descend together to s=1; the terminal
  cross-convolution can lack one Vandermonde moment. Retained the actual r=1
  terminal violation. The r>=2 terminal screen was inconclusive, with no violation.
- Independent root-sum parity/cross-moment checks and existing primal/dual
  checking support the derivation. Classification: mathematical progress from
  the ordinary structural proof, not from finite agreement or tooling.

## Completed on 2026-10-01 (Thursday formalisation)

- Proved strictly positive fractional-part order and explicit base-two size;
  identified actual polynomial degree/trailing degree for Q=t^m R and proved
  the certificate-to-product formula 2^(d-j).
- Product lower bound is equivalent to a nonzero coefficient by d+N, including
  the zero fractional-part case. This exposes the structural proof obligation;
  it does not establish the global bound. Classification: verification/infrastructure.
- Full Lean build and boundary controls pass with standard axioms only. No new
  search, no expanded attainment family, no retired binary example formalisation.

## Completed on 2026-09-30 (Wednesday computation)

- Ordinary complete support proof: R=1-t^(N-1)+t^N,m=9N+3 has j=2N,
  terminal -N/2 and defect N for every r>=3. Retained the r=2 failure and
  r=1 comparisons. No all-degree bound, generic optimum or novelty claim.
- Added exact support-interval enumeration and cancellation partitions, with
  independent dense and root-sum checks. Seven old scales validate the proof
  tables; no search expansion or new Lean theorem is claimed.
- All 41 Python tests and three Lean exports pass. Primary sources refreshed;
  no later characteristic-two resolution found in scoped searches.

## Completed on 2026-09-29 (Tuesday formalisation)

- Proved the generic coefficient identity for actual mathlib Laurent products
  in x=t^(-1), polynomial evaluation, Hankel equivalence and certificate transport.
- Transferred named binary j=24, F_17 j=16 and F_3 r1 j=6 witnesses, and the binary
  optimum for every degree-nine polynomial with nonzero constant term.
- Kernel-checked shift-sign, zero-index, a_0 and terminal-boundary controls.
  Norm/product exponent and original Lai–Sprang root-sum equality remain unproved.
- Full Lean build and all 36 Python tests pass; three saved exports match.
  No new finite box, global bound, novelty claim or characteristic-two resolution.

## Completed on 2026-09-28 (Monday computation)

- Tested the three-term family in 11 prescribed fields with exact root-sum
  readback; retained six r=1 comparisons and eight primal/dual fixed-input optima.
- N=4 failure has an ordinary all-r=2 explanation; at p=5,13,29 even the
  optimal degree-four multiplier at m=39 has j=4. The auxiliary N-bound survives.
- At N=8,...,256 the prescribed family attains j=2N. This is finite evidence,
  not a proof for all r>=3, all-prime optimality or a new main-conjecture result.
- All36 Python tests and three saved exports pass. Primary literature refreshed;
  no later characteristic-two resolution found in scoped searches. No Lean edits.

## Completed on 2026-09-27 (Sunday integration)

- Added an exact F_2 supplied-relation screen modulo x^M, with independent
  recursive-stream/full-convolution readback. Five encoding cases through
  coefficient 1023; signed Rudin–Shapiro fails at coefficient 3.
- Derived the three baseline quadratic equations from their exact recurrences,
  with primary attribution. Paperfolding is now explicitly retired alongside
  Thue–Morse and Rudin–Shapiro via the known quadratic-series t-LC result.
- Finite agreement alone does not prove a relation. A delayed-tail mutation
  passes at precision 64 and fails at 65. This is a reusable screening primitive,
  not an exhaustive algebraicity search or a new main-conjecture result.
- Integrated finite/formal boundaries and reran Python, saved exports and Lean.
  Next Monday: three-term Lai–Sprang witness across other N; next Tuesday:
  Laurent coefficient bridge, then generic degree-zero support/attainment.

## Completed on 2026-09-26 (Saturday formalisation)

- Defined the infinite Lai–Sprang support-formula stream, proved odd-part and
  dyadic invariance, and transferred the saved F_17 optimum to that stream.
- Kernel-checked F_17 R=1,m=81,j=16 and F_3 R=1+t^2,m=2,j=6 directly.
  Root-sum equality, all-shift/global bounds and Laurent norms remain unproved.
- Corrected Rudin–Shapiro attribution: qualitative t-LC follows from published
  quadratic-series results; explicit-family novelty remains unestablished.
- Sunday integration completed on 27 September; the three-term experiment
  remains queued for Monday.

## Completed on 2026-09-25 (Friday computation)

- Ordinary proof for every k>=0 of the proposed Rudin–Shapiro family, including
  cancellation at k=0. Defect 2L-1 is unbounded; retire this binary candidate.
- Retained 13 exact sparse witnesses and five independently checked small
  primal/dual optima. No unresolved scales; maximum retained defect 8191.
- All 27 Python tests pass, including independent recurrence readback with
  generation/elimination disabled, cutoff/locality and corruption controls.
  Three Lean exports match. No Lean source changes or build today.
- Primary frontier and binary encoding rechecked. No novelty, characteristic-two
  main resolution or global Lai–Sprang N-bound claimed. Future finite formal
  lemma: binary-block identity and cancellation of four boundary terms.

## Completed on 2026-09-24 (Thursday formalisation)

- Defined infinite binary digit parity using mathlib digits, proved even/odd
  recurrences, uniqueness, and adjacent-difference recurrences at all indices.
- Kernel-identified the saved prefix through index 48, transferring the degree-9,
  shift-15 exact index 24 and optimality to the actual infinite named stream.
  Includes arbitrary endpoint-nonzero vectors and degree-nine polynomials.
- Checked convention controls at zero and at the first index beyond the prefix.
  The global dyadic theorem, valuation identity and Laurent bridge remain open
  formalisation tasks. No new search box or main-conjecture result claimed.

## Completed on 2026-09-23 (Wednesday computation)

- Certified 3072 positive-degree p17 optima and 2064 binary Rudin–Shapiro
  optima in disjoint extensions of the old boxes; no unresolved cases.
- p17 maximum defect 16 attained at d16,m147,j32 with a three-term witness;
  binary maximum 15 at d25,m111,j40 suggests a dyadic family, still unproved.
- Independent root-sum/recursive readback of all records, ten corruption and
  completeness controls, cutoff/locality tests and elimination-disabled readback.
  All 22 Python tests pass; existing Lean exports match. No new Lean theorem.
- Primary frontier rechecked; no later characteristic-2 resolution found in
  scoped searches. Finite agreement supplies no global auxiliary bound.

## Completed on 2026-09-22 (Tuesday formalisation)

- Nonzero scalar invariance of exact certificates and first indices over every
  field; the finite optimum now bounds all vectors with both endpoints nonzero.
- Polynomial reconstruction, degree and nonzero constant-term bridge, including
  degree zero. Checked optima now quantify over actual degree-d polynomials.
- Kernel-checked F_3 scaling and zero-scalar negative control, and saved F_2/F_17
  polynomial optimum corollaries. No Laurent-series or named-stream identification
  was assumed. Existing Python algorithms and finite search boxes are unchanged.

## Completed on 2026-09-21 (Monday computation)

- Proved by binary carries that R=(1+t)(1+t^(2^k)), m=2^(k+1)-1 has
  j=3*2^k for every k>=0 in the binary digit-parity stream. Its defect is
  unbounded, ruling out this stream as a t-adic counterexample. Ordinary proof,
  not Lean; no novelty claim and no general characteristic-2 resolution.
- Exact witnesses at k=0,...,12, independent recurrence readback, and six
  primal/dual optimum certificates for k<=5. All 19 Python tests pass,
  including cutoff, endpoint, duplicate/missing-input and corruption controls.
- Rechecked primary versions and identified relevant existing Thue–Morse
  number-wall discussion; distinguished digit parity from multiplicative
  generalised Thue–Morse products. No new odd-characteristic search this run.

## Completed on 2026-09-20 (Sunday integration)

- Proved on paper that the degree-zero maximum is exactly N for every r>=2;
  sharp witness R=1,m=5N+1. This is not yet a Lean theorem or an all-degree bound.
- Independently checked seven prescribed field witnesses (r=2,...,8) and the
  exhaustive p=17,d=0,m<=128 box; p=17 first attains 16 at m=81.
- Integrated the week's finite/formal evidence, retained the failed r=1 bound
  explicitly, and rechecked current primary-source versions. The binary
  main-conjecture frontier remains unresolved in the sources checked.
- Reran Python, saved-certificate and Lean checks; detailed outputs and timings
  are retained with the dated integration report.

## Completed on 2026-09-19

- Lean soundness of inconsistency and forced-zero-leading-coefficient duals,
  combined primal/dual optimality checker, first-index upper bound, and locality
  through the inclusive m+d+j prefix. Generic commutative-semiring proofs.
- Kernel-checked three selected saved prime-field certificates and five negative
  controls, including degree zero and a forced endpoint. Deterministic exporter
  independently regenerates coefficients; all 13 existing Python tests pass.
- Literature versions rechecked; no new infinite or novelty claim. Polynomial
  and Laurent-series bridges remain unfinished.

## Completed on 2026-09-18

- Exact endpoint-aware affine solver and generic prime-field stream interface.
- Exhaustive cross-checks on all 128 length-7 binary and 243 length-5 ternary
  streams (all documented tiny shifts/degrees), plus tiny Lai–Sprang boxes.
- Independent primal/dual readback of all 7,735 optima in degree 0–16, shift
  0–64 boxes across four odd fields and three binary baselines; no unresolved
  cases. Coefficients independently regenerated by root sums/recurrences.
- Rechecked primary literature versions; no later characteristic-2 resolution
  found in the searched sources. No main-conjecture novelty claimed.

## Completed on 2026-09-17

- Reconciled advertised files/algorithms; replaced unretained historical data with
  a reproducible 914,975-pair enumeration and explicit cutoff accounting.
- Independent root-sum validation and exact witness tests.
- Pinned Lean/mathlib; proved Hankel/prefix equivalence, finite certificate
  soundness, and invariance under tail replacement beyond `m+d+j`.
- Checked F_2 infrastructure and F_3 comparison-prefix certificates in Lean.

## Retired research direction

Searching whether odd characteristics congruent to 1 modulo 4 admit a
main-conjecture counterexample is superseded by Lai–Sprang (2026). Work on their
explicit stream concerns the separate auxiliary sharp-constant hypothesis.
The `N`-bound for `r=1` is already refuted by the documented degree-2 witnesses.
