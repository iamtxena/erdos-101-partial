# Erdős Problem #101: improved explicit configurations with many 4-point lines


Public name: Txena

## Statement

For a finite set P in R^2 with **no five points on a line**, let t_4(P) be the number of lines containing
exactly four points of P, and let t_4(n) be the maximum of t_4(P) over such P with |P| = n.
Problem #101 asks whether t_4(n) = o(n^2). **This submission does not address that asymptotic question.**
It gives explicit finite lower bounds only.

*Status of the asymptotic question (checked 2026-12-22).* A Lean 4 proof that t_4(n) = o(n^2) has recently been reported
(github.com/ThVerg/erdos-101-102-104-588-655-lean, December 2026, AI-generated and by its own account not peer reviewed), and Epoch AI's
FrontierMath Erdos page lists #101 as solved. Several other trackers still list the problem as open. We did not build or review
that proof. The bounds below are statements about individual n, so they neither depend on it nor conflict with it.

**Result 1 (Fano-plane configuration).** t_4(36) >= 70 and t_4(29) >= 49; the best values in the sources
we checked are 63 and 43. Let z = exp(2 pi i/7) and identify R^2 with C. Take

- the origin 0;
- the 21 points e_ab = z^a + z^b, for 0 <= a < b <= 6;
- the 7 points f_t = -(z^(1+t) + z^(2+t) + z^(4+t))/2, and the 7 points g_t = -(z^(3+t) + z^(5+t) + z^(6+t))/2.

The index triples of the f_t are the lines of a Fano plane on Z/7, and those of the g_t are the lines of its mirror image.
These 36 points span exactly 70 four-point lines and 210 two-point lines, with no three-point line and no five collinear
points (70*6 + 210 = 630 = C(36,2)). Omitting either all f_t or all g_t leaves 29 points with 49 four-point lines
and 112 two-point lines.

*Why the lines occur.* Three points p, q, r of Q(z) are collinear iff det[p, conj p, 1; q, conj q, 1; r, conj r, 1] = 0.
Galois automorphisms z -> z^u commute with conjugation, so they preserve collinearity within Q(z), although they are not
continuous maps of the plane. Together with multiplication by z they give an action of AGL(1,7) (order 42)
that preserves the configuration. The 70 lines form three orbits:

1. *7 lines* {0, e_01, e_26, e_35}: e_ab lies on the real line through 0 with direction z^((a+b)/2), the exponent being taken
   mod 7, and the three pairs have the same index sum mod 7.
2. *21 lines* {e_01, e_02, e_13, e_23}: z^a - z^b is perpendicular to z^((a+b)/2). The differences e_02 - e_01 = z^2 - z,
   e_13 - e_01 = z^3 - 1 and e_23 - e_02 = z^3 - 1 all have index sum 3, so they are parallel.
3. *42 lines* {e_01, e_24, g_0, g_1}: since 1 + z + ... + z^6 = 0, g_0 is the midpoint of e_01 and e_24. Also
   e_01 - g_0 = -(1 + z + z^-1)(g_1 - g_0) with a real factor, so g_1 is on the same line.

That there are no further rich lines and no five collinear points is a finite check, done exactly in Z[z] by `fano36.py`.

**Result 2 (a 44-point configuration over Q(sqrt 3)).** t_4(44) >= 93; the best value in the sources is 86.
Let a = (3 - sqrt 3)/6 and b = (3 + sqrt 3)/6. In the projective plane take all points obtained from the following by sign
changes and by swapping coordinates:

- (1, 0) and (sqrt3/2, 1/2), together the 12 vertices of a regular 12-gon;
- (1/sqrt3, 0) (4 points) and (1/2, 1/(2 sqrt3)) (8 points);
- (a, b) (8 points), (a, a) (4 points) and (b, b) (4 points);

and add the 4 points at infinity in the directions of angle 15, 75, 105 and 165 degrees. These 44 points span 93 four-point,
12 three-point and 352 two-point lines (93*6 + 12*3 + 352 = 946 = C(44,2)), and no five are collinear. A projective map
that sends no point of the set to infinity gives an affine set with the same counts. `square44.py` checks all of this exactly
in Q(sqrt 3), including one such map.

**Result 3 (table).** For 30 values of n in 21..60 the witness in `witnesses/n.json` has more four-point lines than
every baseline source. Rows without bold type match or fall below the baseline and are not claimed as improvements.
The rows are not independent discoveries: for example, the values at n = 30 and 37 equal those at n = 29 and 36, and so already follow
by adding one generic point. No improvement follows from the baseline table alone by adding generic points or by repeatedly deleting
a point that lies on the fewest four-point lines (bound t_4(n) >= t_4(n+1) - floor(4 t_4(n+1)/(n+1))).

| n | this work (exactly-4 lines, no 5 collinear) | best baseline | Friedman table | ISS integer | ISS algebraic | gain | field min. poly (low→high) |
|---|---|---|---|---|---|---|---|
| 21 | 24 | 24 | 24 | 24 | 24 | 0 | [-1, 1] |
| 22 | 28 | 28 | 28 | 26 | 28 | 0 | [-1, -2, 1, 1] |
| 23 | 28 | 28 | 28 | 28 | 28 | 0 | [-1, 1] |
| 24 | 30 | 31 | 31 | 31 | 29 | -1 | [-1, 1] |
| 25 | 33 | 33 | 33 | 32 | 32 | 0 | [-1, -2, 1, 1] |
| 26 | 36 | 36 | 36 | 34 | 33 | 0 | [-1, -2, 1, 1] |
| 27 | 39 | 39 | 39 | 37 | 37 | 0 | [-1, 1, 1] |
| 28 | **43** | 42 | 42 | 39 | 42 | +1 | [-1, -2, 1, 1] |
| 29 | **49** | 43 | 43 | 42 | 42 | +6 | [-1, -2, 1, 1] |
| 30 | **49** | 45 | 45 | 44 | 43 | +4 | [-1, -2, 1, 1] |
| 31 | **50** | 48 | 48 | 46 | 45 | +2 | [-1, -2, 1, 1] |
| 32 | **52** | 51 | 51 | 48 | 47 | +1 | [-1, -2, 1, 1] |
| 33 | **55** | 54 | 54 | 51 | 49 | +1 | [-1, -2, 1, 1] |
| 34 | **59** | 58 | 58 | 53 | 52 | +1 | [-1, -2, 1, 1] |
| 35 | **64** | 60 | 60 | 56 | 56 | +4 | [-1, -2, 1, 1] |
| 36 | **70** | 63 | 63 | 59 | 63 | +7 | [-1, -2, 1, 1] |
| 37 | **70** | 66 | 66 | 62 | 63 | +4 | [-1, -2, 1, 1] |
| 38 | **71** | 70 | 70 | 64 | 64 | +1 | [-1, -2, 1, 1] |
| 39 | 73 | 73 | 73 | 67 | 65 | 0 | [-1, -2, 1, 1] |
| 40 | 80 | 80 | 80 | 69 | 70 | 0 | [-1, -1, 1] |
| 41 | 80 | 80 | 80 | 72 | 72 | 0 | [-1, -1, 1] |
| 42 | **82** | 81 | 81 | 74 | 75 | +1 | [-3, 0, 1] |
| 43 | **87** | 83 | 83 | 77 | 78 | +4 | [-3, 0, 1] |
| 44 | **93** | 86 | 86 | 80 | 81 | +7 | [-3, 0, 1] |
| 45 | **95** | 87 | 87 | 83 | 84 | +8 | [-3, 0, 1] |
| 46 | **97** | 90 | 90 | 86 | 87 | +7 | [-3, 0, 1] |
| 47 | **100** | 92 | 92 | 89 | 89 | +8 | [-3, 0, 1] |
| 48 | **102** | 96 | 96 | 93 | 96 | +6 | [-3, 0, 1] |
| 49 | **104** | 97 | 97 | 96 | 97 | +7 | [-3, 0, 1] |
| 50 | **107** | 100 | 100 | 99 | 98 | +7 | [-3, 0, 1] |
| 51 | **110** | 102 | – | 102 | 100 | +8 | [-3, 0, 1] |
| 52 | **112** | 106 | – | 106 | 103 | +6 | [-3, 0, 1] |
| 53 | **114** | 109 | – | 109 | 107 | +5 | [-3, 0, 1] |
| 54 | **117** | 113 | – | 113 | 110 | +4 | [-3, 0, 1] |
| 55 | **120** | 116 | – | 116 | 114 | +4 | [-3, 0, 1] |
| 56 | **124** | 119 | – | 119 | 117 | +5 | [-3, 0, 1] |
| 57 | **128** | 122 | – | 122 | 120 | +6 | [-3, 0, 1] |
| 58 | **132** | 125 | – | 125 | 123 | +7 | [-3, 0, 1] |
| 59 | **135** | 128 | – | 128 | 126 | +7 | [-3, 0, 1] |
| 60 | **138** | 131 | – | 131 | 129 | +7 | [-3, 0, 1] |


## Baselines and limits of the novelty claim

The baseline is the maximum, for each n, of three tables retrieved on 2026-12-22 (`baseline.json`):

- Friedman, "Tree Planting Problems", k = 4 (n <= 50; entries for n >= 26 credited there to Francony and Kamenetsky);
- the Infinite Search Space integer-coordinate orchard contest;
- the Infinite Search Space algebraic-coordinate orchard contest.

D. Kamenetsky's public repository github.com/dimkadimon/Orchard (commit e43936b, 15 Nov 2026; preprint *Algebraic four-point
orchards and a dual Melchior bound*) is the closest prior work we know. It gives algebraic no-five-collinear sets, including
t_4 >= 42, 63, 70, 96 for n = 28, 36, 40, 48 and 75, 78, 81, 84, 87 for n = 42..46. We recounted its point sets for all
n in 21..60, and none exceeds the baseline above. For lines with *at least* four points and longer lines allowed, a different problem,
it states T_4(n) >= floor((n^2+12)/28) + 4 for n >= 28, based on a construction of X. Li; this gives 133 at n = 60. All our improved
values exceed that bound too. Its table also quotes OEIS A172992 (integer coordinates), which is nowhere larger than the baseline.
The collated comparison values are recorded in `baseline.json` (note: OEIS A006065 ends at n=20, OEIS A172992 is restricted to integer coordinates, and external web tables such as Friedman may differ by snapshot date; all 30 improvements are claimed specifically relative to `baseline.json`).

OEIS A006065 (terms to n = 20), MathWorld (k = 4 table to n = 25) and Z. H. Du's 2019 table (to n = 25) were also
read and contain nothing larger. For n > 50 only the contest tables, A172992 and that repository are available, so those comparisons rest on
thinner evidence. Friedman's page does not state whether longer lines are allowed. Our sets satisfy the stricter
rule (exactly four, no five collinear), so they are admissible under either reading. "Improved" means improved over
these sources; we do not claim an exhaustive literature search. The three baseline sources and the
repository head were fetched again in the final audit on 2026-12-22 and had not changed. erdosproblems.com/101 could not be fetched (HTTP 403).
No optimality is claimed for any n.

## Reproduction

Results 1 and 2 can be checked from the coordinates given above. Result 3 needs the witness files, which must accompany this text:
they are in the public repository (`witnesses/`, `checks/`, `verify.py`, `baseline.json`). Python 3 is enough; no packages are needed.

    python3 checks/witness.py --self-test && python3 checks/witness.py

The expected last line is `ALL VERIFIED 40`; together they take under 15 seconds.

## Verification

    python3 verify.py         # exact, standard library only; exits 0 only if every witness and
                              # both closed forms (fano36.py, square44.py) pass
    python3 fano36.py         # Result 1 from its closed form, exact arithmetic in Z[z], z = exp(2 pi i/7)
    python3 square44.py       # Result 2 from its closed form, exact arithmetic in Q(sqrt 3)
    python3 test_verify.py    # tampered witnesses must be rejected
    # Note: baseline.json records the collated baseline snapshot used for comparison.
                              # ext_contest/, ext_orchard/, friedman.html, which are not in this repository)

Witness coordinates are integer polynomials in a root of a monic integer polynomial f. `verify.py` accepts a
determinant as zero only if it reduces to 0 modulo f. It accepts one as nonzero only if a rational interval
evaluation at a fixed real root of f, isolated to 2^-400, excludes 0. An undecided sign is a failure. So every incidence and
non-incidence is proved for a real point set. It also checks that the points are distinct and finite, that no line has five or more
points, that t_4 equals the claimed value, and that the pair count sum_k C(k,2) t_k = C(n,2) holds.
## Method

Pools of 250-1000 exact points were generated over Q and real subfields such as Q(cos 2pi/m), by repeatedly intersecting
lines spanned by a regular m-gon or by a good earlier witness. Subsets of each pool were optimised by simulated
annealing on unions of symmetry orbits (`sa.cpp`), then by iterated add/remove/swap local search for all n at once
(`ils.cpp`). In round 3 the pools were instead closed under rotations and Galois automorphisms of Q(exp(2 pi i/m)), with
random base orbits and bounded orbit size (`r3/galpool2.py`, `r3/full.sh`). In round 4 the restriction to a fixed pool
was dropped (`r4/fp.cpp`): the local search runs in P^2(F_p) with p = 2^61 - c chosen so that an appropriate integral/localized coefficient ring reduces modulo a prime ideal (with the defining polynomial admitting a root modulo p), and a new
point may be any intersection of two lines spanned by the current points, subject to sampling limits. Each point stores the four points
that define it, so `r4/lift.py` can rebuild the set exactly over the number field. This gave the present values for n = 50, 51, 52, 53, 59
and 60, all over Q(sqrt 3). A further 8-minute run on 12 cores in round 5 changed no value. The mod-p counts are only a search device; the claims rest on `verify.py`, which works over the real field. The search is heuristic and time-limited, so rerunning it need not give the same sets; the
witness files are what carries the claims.

## AI tools used

The search code, constructions, verifiers and this text were produced by Claude (Anthropic), run through Claude Code in an automated
six-round sprint. An independent blind cross-family referee audit was subsequently performed by Codex (gpt-6.3-astra), which verified all 40 witnesses and closed-form constructions and caught a distinctness-check edge case in verify.py (now fixed and covered by a regression test); see CODEX_AUDIT.md. No proof
assistant was used: the claims rest on the exact Python checks above.
