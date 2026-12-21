# Matrix Fermat conjecture

Research on a dimension-dependent extension of Fermat's Last Theorem.

## Principal conjectures (2026-12-20)

**Conjecture A (commutative Matrix FLT).** Let \(X,Y,Z\in M_d(\mathbb Q)\) be pairwise commuting, symmetric, positive-definite matrices. For every integer \(n\ge 3\),

$$X^n+Y^n=Z^n\quad\Longrightarrow\quad d\ge n-1.$$

**Conjecture B (Matrix FLT; principal conjecture).** Let \(X,Y,Z\in M_d(\mathbb Q)\) be symmetric, positive-definite matrices. For every integer \(n\ge 3\),

$$X^n+Y^n=Z^n\quad\Longrightarrow\quad d\ge n-1.$$

There is **no commutativity assumption** in B; commuting triples are permitted. Neither conjecture requires entrywise positivity, positivity of all minors (matrix total positivity), distinctness, or primitivity. Positive definiteness is strict. Rational and integral formulations are equivalent by clearing a common denominator. Both recover classical FLT at \(d=1\).

Strict positive definiteness cannot be dropped: semidefinite matrices give diag(1,0)^n+diag(0,1)^n=I^n for every n, and nonsingular indefinite matrices already give a noncommuting 2-by-2 solution of X^4+Y^4=Z^4 ([verify_indefinite.py](verify_indefinite.py); details in the [unrestricted notes](notes/unrestricted-positive-definite.md)).

In a solution, if any two matrices commute, all three commute, by uniqueness of positive-definite matrix roots. Thus genuine noncommutation is an unambiguous alternative.

Write \(D(n)\) for the minimum dimension in B, and \(D_{\rm c}(n)\) for the minimum dimension among commuting solutions (infinity if none exist). The conjectures are \(D_{\rm c}(n)\ge n-1\) and \(D(n)\ge n-1\), respectively; \(D(n)\le D_{\rm c}(n)\).

## Current status

| Exponent | Conjectured lower bound | Commuting | Without commutativity |
|---|---:|---|---|
| 3 | 2 | D_c(3) = 2 | D(3) = 2 |
| 4 | 3 | D_c(4) >= 4 | Open at dimension 2 |
| 5 | 4 | D_c(5) >= 7 | Open at dimensions 2–3 |
| 6 | 5 | Open in general | Open in general |
| 7 | 6 | D_c(7) >= 10 (literature-reported; supporting proof not independently audited here) | Open in general |
| General | n−1 | Conjectural | Conjectural |

The quartic commuting bound follows from Aigner's classification of quadratic Fermat quartic points (the only quadratic field with a nonzero solution is imaginary) together with Faddeev's result that every cubic point lies on a line through a rational point; convexity of the real quartic oval then rules out totally real cubic points ([convexity notes](notes/convexity-and-genus-bound.md)). The quintic bound follows from Kraus's exclusion of totally real nontrivial points of degree <=5 and his classification of degree-six totally real points: the full coordinate-permutation Galois orbit is incompatible with positivity of both normalized coordinates in every embedding. Kraus also reports the septic lower bound, citing Sall and Tzermias.

The table records lower bounds, not exact minima except for the cubic. Neither principal conjecture is proved in general. Finite searches are not proofs of nonexistence over Q.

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

Both have been verified exactly. Run [verify_noncommuting.py](verify_noncommuting.py) with Python 3. Noncommutation is therefore not automatic, even under strict positive definiteness, but these examples satisfy the proposed dimension bound.

### Original matrix-cubes question: resolved

The original question asked for symmetric, strictly entrywise-positive, positive-definite integer 3-by-3 matrices with X^3+Y^3=Z^3. The February 2, 2026 exploration excluded entries up to 7 by exact search. Claude reported this commuting witness on December 20, independently verified by ChatGPT using exact integer arithmetic:

    X = [[4105,6872,6379],[6872,16378,13247],[6379,13247,17851]]
    Y = [[3147,5412,5424],[5412,12519,11580],[5424,11580,13599]]
    Z = [[4662,7881,7437],[7881,18648,15540],[7437,15540,20313]]

The leading minors are respectively (4105,20007306,131748884235), (3147,10107549,26999586387), (4662,24826815,168701386743). All are positive. The matrices commute pairwise and with A=[[1,1,2],[1,2,5],[2,5,2]].

Run [verify.py](verify.py) to check the identity, minors, positivity and commutation. The reported conic construction in the totally real discriminant-8745 field is a lead for further documentation; the explicit witness is independent of that construction.

## Arithmetic foundations and prior literature

For a commuting triple, the rational algebra generated by X Z^{-1}, Y Z^{-1} is a product of totally real fields. Each field factor K has degree at most d and supplies a normalized point x^n+y^n=1 whose coordinates are positive under every real embedding of K. This number-field **total positivity is a consequence**, not an additional hypothesis on matrix entries or minors.

Let e(n) be the minimum degree of such a normalized algebraic point. The exploratory reduction and four-copy trace-form realization give

$$e(n)\le D_{\rm c}(n)\le 4e(n).$$

Pop's largeness theorem for the totally real algebraic field gives finiteness of e(n) for each n (apply it to exponent 2n and square the coordinates). The [dimension notes](notes/dimension-conjectures.md) also give a prime-power asymptotic result and nonconstructive existence arguments for genuinely noncommuting triples in some dimension. Those exploratory deductions need independent publication-level audit.

**Debarre–Klassen connection.** In their 1992 preprint (published 1994), Debarre and Klassen ask whether all points of degree <=p−2 on the Fermat curve for prime p>=5 lie on the line x+y=z. Totally positive normalized points cannot lie on that line, because x^p+y^p < (x+y)^p for positive x,y. An affirmative answer would imply Conjecture A at those prime exponents. Jarvis and Meekin state a broader all-exponent formulation; exceptional solutions over nonreal fields require care. Unlike ordinary FLT, the sharp dimension bound at prime exponents and exponent four does not automatically imply the linear bound at all composite exponents.

**Genus bound.** The [convexity notes](notes/convexity-and-genus-bound.md) show that, for n>=8, all but finitely many points of degree <=n−1 fail to be totally positive. They also propose the sharper commuting conjecture D_c(n) >= (n−1)(n−2)/2+1, the genus of the Fermat curve plus one, which matches every proven case (n=3, 4, 5).

Kraus's recent question about the least degree of a totally real nontrivial Fermat point is a closely related arithmetic predecessor. The matrix problem imposes a particular rational symmetric realization as well as positivity. The noncommuting version is not covered by this number-field reduction.

Selected references:
- O. Debarre and M. Klassen, [Points of Low Degree on Smooth Plane Curves](https://arxiv.org/abs/alg-geom/9210004), 1992 preprint, published 1994.
- F. Jarvis and P. Meekin, [The Fermat equation over Q(sqrt(2))](https://www.afjarvis.org.uk/maths/jarvismeekin08-fermat-jnt3079.pdf), Conjecture 1.2.
- A. Kraus, [Points totalement réels de la courbe x^5+y^5+z^5=0](https://doi.org/10.5802/jtnb.1328), J. Théor. Nombres Bordeaux 37 (2025).
- A. Aigner, Über die Möglichkeit von x^4+y^4=z^4 in quadratischen Körpern, Jahresber. Deutsch. Math.-Ver. 43 (1934), 226–228.
- P. Tzermias, [Parametrization of low-degree points on a Fermat curve](https://www.impan.pl/shop/en/publication/transaction/download/product/83103), Acta Arith. 108 (2003).
- A. Khazanov, Fermat's Equation in Matrices, Serdica Math. J. 21 (1995), 19–40.
- M. Le and C. Li, On Fermat's equation in integral 2×2 matrices, Period. Math. Hungar. 31 (1995), 219–222.
- A. Grytczuk and I. Kurzydło, [Note on the matrix Fermat's equation](https://nntdm.net/volume-17-2011/number-2/04-11/), 2011.
- M.-T. Chien and J. Meng, [Fermat's equation over 2-by-2 matrices](https://doi.org/10.4134/BKMS.b200403), Bull. Korean Math. Soc. 58 (2021), 609–616. The abstract identifies nonexistence results for particular matrix classes; the full hypotheses still need checking.
- Barnett and Weitkamp (1961), [Fermat conjecture for matrices](https://www.math.uaic.ro/~annalsmath/pdf-uri_anale/F1%281961%29/1%20F1%201961.pdf), earlier trace/determinant criteria.

The exact all-dimension positive-definite conjectures were not located in our preliminary priority search; this is **not a claim of established originality**. The commuting version is explicitly related to Debarre–Klassen, and the prior matrix literature must be fully audited.

## Noncommuting research and next targets

The [unrestricted positive-definite notes](notes/unrestricted-positive-definite.md) give an exact necessary-and-sufficient spectral criterion for noncommuting 2-by-2 rational SPD solutions, as well as necessary Loewner-order and strict determinant inequalities in general dimension.

Reproducible finite searches:
- [Entry search](search_unrestricted_entries.cpp): for n=4, integer entries of absolute value <=45 excluded; for n=5,6,8,9, bounds <=35 excluded.
- [Spectral search](search_spectral_invariants.cpp): for n=4, integral trace parameters through 70 and admissible integral spectral parameters excluded for noncommuting solutions; for n=5, traces through 30. The spectral criterion is exact, but the parameter range searched is finite.

Research priorities:
1. Prove or disprove Conjecture B at n=4, d=2 (the first unresolved case).
2. Investigate n=5, d=2,3 and n=6, d=2,3,4.
3. Study totally positive low-degree Fermat points and rational symmetric realizations, including sharp commuting bounds.
4. Pursue weaker asymptotic conjectures D(n)→infinity and D_c(n)→infinity; distinguish these from the stronger linear bounds.
5. Complete literature/priority and proof audits.

This repository is a research record, not a claim that the general conjectures have been settled.
