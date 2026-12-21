# Detailed research background

Research record from December 20, 2026, retained from the original README. See the [project overview](../README.md) for the principal conjectures and current status.

## Principal conjectures (2026-12-20)

**Conjecture A (commutative Matrix FLT).** Let \(X,Y,Z\in M_d(\mathbb Q)\) be pairwise commuting, symmetric, **invertible** matrices (no positive-definiteness assumption). For every integer \(n\ge 3\),

$$X^n+Y^n=Z^n\quad\Longrightarrow\quad d\ge n-1.$$

**Conjecture B (Matrix FLT; principal conjecture).** Let \(X,Y,Z\in M_d(\mathbb Q)\) be symmetric, positive-definite matrices. For every integer \(n\ge 3\),

$$X^n+Y^n=Z^n\quad\Longrightarrow\quad d\ge n-1.$$

**Conjecture C (commutative SPD Matrix FLT).** Let \(X,Y,Z\in M_d(\mathbb Q)\) be pairwise commuting, symmetric, positive-definite matrices. For every integer \(n\ge 3\),

$X^n+Y^n=Z^n\quad\Longrightarrow\quad d\ge n-1.$

| Hypothesis | A: commuting invertible | B: unrestricted SPD | C: commuting SPD |
|---|---|---|---|
| Rational, symmetric | Required | Required | Required |
| Invertible | Required | Automatic | Automatic |
| Positive definite | Not required | Required | Required |
| Pairwise commuting | Required | Not required | Required |

There is **no commutativity assumption** in B; commuting triples are permitted. None of the three conjectures requires entrywise positivity, positivity of all minors (matrix total positivity), distinctness, or primitivity. Positive definiteness in B and C is strict. Rational and integral formulations are equivalent by clearing a common denominator. All three recover classical FLT at \(d=1\). A and B each imply C, but neither is known to imply the other. C is the original commuting SPD conjecture, retained separately because its extra restrictions may allow substantially stronger dimension bounds.

Invertibility is essential in A: the singular commuting projections diag(1,0) and diag(0,1) sum to I and satisfy the equation for every n. Strict positive definiteness cannot be replaced by invertibility in B, as demonstrated by the counterexamples below.

In an SPD solution, if any two matrices commute, all three commute, by uniqueness of positive-definite matrix roots. This observation is not asserted for arbitrary invertible symmetric matrices. Thus genuine noncommutation is an unambiguous alternative.

Write \(C(n)\) for the minimum dimension among invertible commuting symmetric solutions (A), \(D(n)\) for the minimum dimension among symmetric positive-definite (SPD) solutions (B), and retain \(D_{\rm c}(n)\) for the commuting SPD minimum (Conjecture C). A, B and C assert \(C(n)\ge n-1\), \(D(n)\ge n-1\) and \(D_{\rm c}(n)\ge n-1\), respectively. Note that the function C(n) denotes the minimum for Conjecture A, not Conjecture C. Both \(C(n)\le D_{\rm c}(n)\) and \(D(n)\le D_{\rm c}(n)\); there is no immediate comparison between C(n) and D(n). The minimum is taken as infinity if no solution exists.

## Current status

| Exponent | Conjectured lower bound | A: invertible commuting C(n) | C: commuting SPD D_c(n) | B: unrestricted SPD D(n) |
|---|---:|---|---|---|
| 3 | 2 | = 2 | = 2 | = 2 |
| 4 | 3 | = 4 | >= 4 | Open at dimension 2 |
| 5 | 4 | >= 6 (also <= 24) | >= 7 | Open at dimensions 2–3 |
| 6 | 5 | Open in general | Open in general | Open in general |
| 7 | 6 | >= 10 (*) | >= 10 (*) | Open in general |
| General | n−1 | Conjectural | Conjectural | Conjectural |

(*) Literature-reported; supporting proof not independently audited here.

The quartic lower bound follows from the classical low-degree classification and convexity of the real quartic oval. The [audited quartic notes](quartic-commuting.md) reconstruct Faddeev's classification via the 32 rational divisor classes using Ishitsuka–Ito–Ohshita's published Jacobian basis (Appendix A.1), and give a sharp dimension-four witness. Thus C(4)=4; the SPD minimum D_c(4) is not determined. Kraus's exclusion of totally real nontrivial points of degree <=5 proves C(5)>=6. His totally real sextic points and the four-copy realization below give C(5)<=24. The stronger SPD bound D_c(5)>=7 uses his classification of degree-six totally real points: the full coordinate-permutation Galois orbit is incompatible with positivity of both normalized coordinates in every embedding. Kraus also reports the septic lower bound, citing Sall and Tzermias.

Exact minima are recorded for the cubic and for the invertible commuting quartic; the other bounds are lower bounds. None of the three conjectures is proved in general. Finite searches are not proofs of nonexistence over Q.

## Why B requires positive definiteness: exact counterexamples

**Quartic, dimension 2 (Claude).** The symmetric nonsingular integer matrices

    X = [[34,0],[0,68]]
    Y = [[5,-14],[-14,97]]
    Z = [[-34,-17],[-17,102]]

satisfy X^4+Y^4=Z^4 and do not commute. X and Y are positive definite; Z has determinant −3757 and is indefinite. This would violate B without positive definiteness (2 < 4−1).

**Every odd exponent, dimension 4 (ChatGPT).** The fixed symmetric integer triple

    X = [[2,0,0,0],[0,0,-2,0],[0,-2,0,0],[0,0,0,-2]]
    Y = [[-1,1,1,1],[1,1,1,-1],[1,1,-1,1],[1,-1,1,1]]
    Z = [[1,1,1,1],[1,1,-1,-1],[1,-1,-1,1],[1,-1,1,-1]]

has X+Y=Z and X^2=Y^2=Z^2=4I. Each has eigenvalues 2,2,−2,−2, determinant 16, and is invertible but indefinite. X and Y do not commute. For every odd n, each nth power is 2^(n−1) times the matrix itself, so X^n+Y^n=Z^n. At every odd n>=7, d=4<n−1. This also rules out a dimension-growth-to-infinity conjecture for symmetric invertible matrices without commutativity or positivity.

Run [verify_indefinite.py](../verify_indefinite.py) to verify the identities exactly, including the identities proving the full infinite odd-exponent family. Neither nonsingular example contradicts A, B or C: they are noncommuting and not SPD. The variant requiring only rationality, symmetry and invertibility without commutativity is disproved.

## Exact invertible commuting quartic: C(4)=4

Let A=[[15,12],[12,-15]], B=[[22,34],[34,-22]]. Take X=A⊗I_2, Y=I_2⊗B and Z=41I_4, explicitly:

    X = [[15,0,12,0],[0,15,0,12],[12,0,-15,0],[0,12,0,-15]]
    Y = [[22,34,0,0],[34,-22,0,0],[0,0,22,34],[0,0,34,-22]]
    Z = 41 I_4

They are commuting symmetric invertible integer matrices. Since X^2=369I_4, Y^2=1640I_4 and 369^2+1640^2=41^4, they satisfy the quartic equation. Both X and Y are indefinite, so this proves the upper bound for C(4), not D_c(4). Together with the lower bound it proves **C(4)=4**.

See [quartic-commuting.md](quartic-commuting.md) for the audited proof and run [verify_quartic_commuting.py](../verify_quartic_commuting.py) for exact verification of the witness and all 32 divisor classes. Credit Faddeev for the classical classification, Ishitsuka–Ito–Ohshita for the published Jacobian computation, Gemini for the reconstruction, and ChatGPT for the explicit matrix witness. Matrix-result priority has not been exhaustively checked.

## Exact cubic examples

A small commuting solution is

    X = [[5,1],[1,4]]
    Y = [[4,-1],[-1,5]]
    Z = [[6,0],[0,6]]

Here X+Y=9I, det(X)=det(Y)=19, all three matrices are symmetric positive definite, and X^3+Y^3=216I=Z^3. Scalar FLT proves minimality of dimension 2. A strictly entrywise-positive commuting size-two witness also appears in the dimension notes.

A genuinely noncommuting solution is

    X = [[57,-24],[-24,43]]
    Y = [[32,9],[9,33]]
    Z = [[65,-15],[-15,55]]

The determinants are 1875, 975, 3350; the commutator XY−YX=[[0,102],[-102,0]]. A second, strictly entrywise-positive noncommuting solution is

    X = [[92455,8405],[8405,25215]]
    Y = [[38130,18245],[18245,29110]]
    Z = [[95302,11441],[11441,39178]]

Both have been verified exactly. Run [verify_noncommuting.py](../verify_noncommuting.py) with Python 3. Noncommutation is therefore not automatic, even under strict positive definiteness, but these examples satisfy the proposed dimension bound.

### Original matrix-cubes question: resolved

The original question asked for symmetric, strictly entrywise-positive, positive-definite integer 3-by-3 matrices with X^3+Y^3=Z^3. The February 2, 2026 exploration excluded entries up to 7 by exact search. Claude reported this commuting witness on December 20, independently verified by ChatGPT using exact integer arithmetic:

    X = [[4105,6872,6379],[6872,16378,13247],[6379,13247,17851]]
    Y = [[3147,5412,5424],[5412,12519,11580],[5424,11580,13599]]
    Z = [[4662,7881,7437],[7881,18648,15540],[7437,15540,20313]]

The leading minors are respectively (4105,20007306,131748884235), (3147,10107549,26999586387), (4662,24826815,168701386743). All are positive. The matrices commute pairwise and with A=[[1,1,2],[1,2,5],[2,5,2]].

Run [verify.py](../verify.py) to check the identity, minors, positivity and commutation. The reported conic construction in the totally real discriminant-8745 field is a lead for further documentation; the explicit witness is independent of that construction.

## Arithmetic foundations and prior literature

For an invertible commuting symmetric triple, the rational algebra generated by X Z^{-1}, Y Z^{-1} is a product of totally real fields. Each field factor K has degree at most d and supplies a normalized point x^n+y^n=1 with xy nonzero. In A, signs of the real conjugates are unrestricted. For commuting SPD solutions (C) the coordinates are positive under every real embedding: number-field **total positivity is a consequence**, not an additional hypothesis on matrix entries or minors.

Let r(n) be the least degree of a totally real field admitting a nonzero normalized Fermat point; let e(n) be the corresponding least degree with both coordinates totally positive. The reduction and four-copy trace-form realization (multiplication by field elements is symmetric with respect to the positive trace form, and invertible if the element is nonzero) yield

$r(n)\le C(n)\le 4r(n),\qquad e(n)\le D_{\rm c}(n)\le 4e(n).$

In particular r(n)<=e(n), and the quartic classification and witness give r(4)=C(4)=4. A is implied by the bound r(n)>=n−1, and C by e(n)>=n−1; the respective converse implications are not established.

Pop's largeness theorem for the totally real algebraic field gives finiteness of e(n) for each n (apply it to exponent 2n and square the coordinates). The [dimension notes](dimension-conjectures.md) also give a prime-power asymptotic result and nonconstructive existence arguments for genuinely noncommuting triples in some dimension. Those exploratory deductions need independent publication-level audit.

**Debarre–Klassen connection.** In their 1992 preprint (published 1994), Debarre and Klassen ask whether all points of degree <=p−2 on the Fermat curve for prime p>=5 lie on the line x+y=z. No nonzero real Fermat point can lie on that line for odd p: among the three nonzero real numbers x, y, −z with sum zero, two have the same sign, and the pth power of the sum of their absolute values is strictly larger than the sum of their pth powers. An affirmative answer would imply Conjecture A at those prime exponents. Jarvis and Meekin state a broader all-exponent formulation; exceptional solutions over nonreal fields require care. Unlike ordinary FLT, the sharp dimension bound at prime exponents and exponent four does not automatically imply the linear bound at all composite exponents.

**Genus bound.** The [convexity notes](convexity-and-genus-bound.md) show that, for n>=8, all but finitely many points of degree <=n−1 fail to be totally positive. They also propose the sharper **commuting SPD** conjecture (strengthening C) e(n), D_c(n) >= (n−1)(n−2)/2+1, the genus of the Fermat curve plus one, consistent with the known lower bounds for n=3,4,5. This is not asserted for C(n) or r(n); indeed r(5)=6.

Kraus's recent question about the least degree of a totally real nontrivial Fermat point is a closely related arithmetic predecessor. A imposes a particular rational symmetric realization but no signs; C imposes total positivity of the normalized points, while B retains positive definiteness without imposing commutativity. The noncommuting version is not covered by this number-field reduction.

Selected references:
- O. Debarre and M. Klassen, [Points of Low Degree on Smooth Plane Curves](https://arxiv.org/abs/alg-geom/9210004), 1992 preprint, published 1994.
- F. Jarvis and P. Meekin, [The Fermat equation over Q(sqrt(2))](https://www.afjarvis.org.uk/maths/jarvismeekin08-fermat-jnt3079.pdf), Conjecture 1.2.
- A. Kraus, [Points totalement réels de la courbe x^5+y^5+z^5=0](https://doi.org/10.5802/jtnb.1328), J. Théor. Nombres Bordeaux 37 (2025).
- A. Aigner, Über die Möglichkeit von x^4+y^4=z^4 in quadratischen Körpern, Jahresber. Deutsch. Math.-Ver. 43 (1934), 226–229.
- D. K. Faddeev, Dokl. Akad. Nauk SSSR 134 (1960), 776–777 (quartic low-degree point classification).
- Y. Ishitsuka, T. Ito and T. Ohshita, [Explicit calculation of the mod 4 Galois representation associated with the Fermat quartic](https://arxiv.org/abs/1804.07109), Int. J. Number Theory (2020), Appendix A.1; DOI 10.1142/S1793042120500451.
- P. Tzermias, [Parametrization of low-degree points on a Fermat curve](https://www.impan.pl/shop/en/publication/transaction/download/product/83103), Acta Arith. 108 (2003).
- A. Khazanov, Fermat's Equation in Matrices, Serdica Math. J. 21 (1995), 19–40.
- M. Le and C. Li, On Fermat's equation in integral 2×2 matrices, Period. Math. Hungar. 31 (1995), 219–222.
- A. Grytczuk and I. Kurzydło, [Note on the matrix Fermat's equation](https://nntdm.net/volume-17-2011/number-2/04-11/), 2011.
- M.-T. Chien and J. Meng, [Fermat's equation over 2-by-2 matrices](https://doi.org/10.4134/BKMS.b200403), Bull. Korean Math. Soc. 58 (2021), 609–616. The abstract identifies nonexistence results for particular matrix classes; the full hypotheses still need checking.
- Barnett and Weitkamp (1961), [Fermat conjecture for matrices](https://www.math.uaic.ro/~annalsmath/pdf-uri_anale/F1%281961%29/1%20F1%201961.pdf), earlier trace/determinant criteria.

The exact all-dimension matrix conjectures were not located in our preliminary priority search; this is **not a claim of established originality**. The commuting version is explicitly related to Debarre–Klassen, and the prior matrix literature must be fully audited.

## Noncommuting research and next targets

The [unrestricted positive-definite notes](unrestricted-positive-definite.md) give an exact necessary-and-sufficient spectral criterion for noncommuting 2-by-2 rational SPD solutions, as well as necessary Loewner-order and strict determinant inequalities in general dimension.

Reproducible finite searches:
- [Entry search](../search_unrestricted_entries.cpp): for n=4, integer entries of absolute value <=45 excluded; for n=5,6,8,9, bounds <=35 excluded.
- [Spectral search](../search_spectral_invariants.cpp): for n=4, integral trace parameters through 70 and admissible integral spectral parameters excluded for noncommuting solutions; for n=5, traces through 30. The spectral criterion is exact, but the parameter range searched is finite.

Research priorities:
1. Prove or disprove Conjecture B at n=4, d=2 (the first unresolved case).
2. Investigate n=5, d=2,3 and n=6, d=2,3,4.
3. Determine D_c(4) for Conjecture C (is it 4?) and C(5) for Conjecture A (is it 6?), using explicit totally real Fermat points and rational symmetric realizations; study the more restrictive totally positive locus for the commuting SPD bounds.
4. Pursue weaker asymptotic conjectures C(n)→infinity and D(n)→infinity (also D_c(n)→infinity); distinguish these from the stronger linear bounds.
5. Complete literature/priority and proof audits.

This repository is a research record, not a claim that the general conjectures have been settled.
