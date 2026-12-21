# Unrestricted rational symmetric positive-definite Matrix Fermat (2026-12-20)

Canonical working conjecture: if X,Y,Z are symmetric positive-definite rational d-by-d matrices with X^n+Y^n=Z^n and n>=3, then d>=n-1. Commutativity and entrywise positivity are not assumed. Common denominator clearing makes the integral formulation equivalent. No proof or counterexample to the dimension bound is claimed here.

## Exact noncommuting cubic witnesses

Compact signed witness:
X=[[57,-24],[-24,43]], Y=[[32,9],[9,33]], Z=[[65,-15],[-15,55]].
Their determinants are 1875, 975, 3350. Their cubes are respectively
[[275625,-195000],[-195000,161875]],
[[40625,29250],[29250,43875]],
[[316250,-165750],[-165750,205750]].
The commutator XY-YX=[[0,102],[-102,0]].

Strictly entrywise-positive witness:
X=[[92455,8405],[8405,25215]], Y=[[38130,18245],[18245,29110]], Z=[[95302,11441],[11441,39178]].
Their determinants are 2260608800, 777084275, 3602845275.
The commutator XY-YX=[[0,1150980700],[-1150980700,0]].
All entries, positivity, identities and noncommutation were checked exactly. The minimum noncommuting dimension for n=3 is therefore 2 (dimension 1 necessarily commutative). Neither example is a counterexample to the working conjecture.

## Spectral reduction in dimension two

Write M=(t I+V(v))/2, where v=(u,w) in Q^2 and V(v)=[[u,w],[w,-u]], and s=|v|^2. SPD iff t>0 and t^2>s. Since V(v)^2=s I, define A_n(t,s), B_n(t,s) by (t+sqrt(s))^n=A_n+sqrt(s)B_n, expanding via binomial polynomials. Then 2^n M^n=A_n I+B_n V(v), B_n>0 under SPD with s>=0.

In a noncommuting triple none of the matrices can be scalar: if any two commute, the unique SPD nth root of the third power belongs to their common commutant, so all commute. For rational pairs (t_i,s_i), s_i>0, t_i>0, t_i^2>s_i, set L_i=s_i B_i^2. Existence of noncommuting rational symmetric SPD matrices with those spectra is equivalent to:

- A_X+A_Y=A_Z;
- s_X is a sum of two rational squares;
- H=4L_XL_Y-(L_Z-L_X-L_Y)^2 is a strictly positive rational square.

Necessity: the vectors satisfy B_X v_X+B_Y v_Y=B_Z v_Z. Their inner product c=(L_Z-L_X-L_Y)/(2B_XB_Y), and det(v_X,v_Y)^2=s_X s_Y-c^2. Hence H=(2 B_X B_Y det(v_X,v_Y))^2. Noncommutation is equivalent to det(v_X,v_Y)!=0.

Sufficiency: choose rational v_X of squared norm s_X, set k=sqrt(H)/(2 B_X B_Y), and use the rational quarter-turn J(u,w)=(-w,u). Put v_Y=(c v_X+k J v_X)/s_X, and v_Z=(B_X v_X+B_Y v_Y)/B_Z. These have the required squared norms and yield a noncommuting SPD solution. Thus the spectral criterion is exact, including rational denominators of arbitrarily large size.

Quartic: A_4=t^4+6t^2s+s^2, B_4=4t(t^2+s). The trace equation becomes a quadric in the three s variables if the traces are fixed; the square condition remains the central arithmetic obstacle.

Cubic compact witness has spectra proportional by t->5t, s->25s to (20,100),(13,13),(24,40). The larger entrywise-positive example comes from (7,17),(4,5),(8,13). Computation is reproducible using the spectral search.

## Exhaustive finite checks
Entry search enumerates X,Y,Z with positive diagonal entries <=H, off-diagonal absolute values <=H, and positive determinant. Simultaneous diagonal sign conjugation lets us assume X off-diagonal nonnegative, while both signs of Y are tested and absolute value of the Z power off-diagonal is used. All powers are computed exactly, and hashes contain the full triple of entries.
- n=4, H=45: 42667 sign representatives (83309 signed matrices), 386084959 tested sign candidates after diagonal pruning; no solution.
- n=5,6,8,9, H=35: 20352 sign representatives (39479 signed matrices); no solution in each run.

Spectral search enumerates integral traces 1<=t<=T and positive integral s<t^2 represented by a pair of integer squares (equivalently by rational squares, for integral s). The exact criterion does not restrict matrix entry denominators. For n=4 T=70: 35545 types, 235032 trace matches, 59818 with nondegenerate real triangle; none passed the rational-square condition. For n=5 T=30: 3346 types, 307 trace matches, 53 nondegenerate triangles; none passed. This rules out only the stated normalized spectral ranges, not all rational solutions. Commuting quartic and quintic exclusions in dimension 2 follow separately from known low-degree Fermat point results.

## General deductions
For any real SPD triple, X^n<Z^n and Y^n<Z^n in Loewner order; operator monotonicity of the positive nth root implies X<Z and Y<Z. Hence for integral triples each diagonal entry of Z strictly exceeds the corresponding entries of both X,Y. Minkowski's determinant inequality gives det(Z)^(n/d)>=det(X)^(n/d)+det(Y)^(n/d). Equality requires X^n,Y^n proportional, hence X,Y proportional. For rational SPD matrices this gives a scalar rational Fermat triple (Z too is proportional by unique SPD root), impossible for n>=3, so the inequality is strict. These are useful necessary filters, not a dimension bound.

## Why strict positive definiteness is needed (2026-12-20)

Without invertibility, even commuting solutions can violate the dimension bound. Without positive definiteness, the unrestricted noncommuting bound fails even for nonsingular matrices. The strengthened commuting conjecture A permits invertible indefinite symmetric matrices and is still open. See the [README](../README.md) for the distinction. Run `python3 verify_indefinite.py` for exact checks.

- **Semidefinite or singular.** diag(1,0)^n + diag(0,1)^n = I^n for every n, so d=2 works for every exponent. Nonsingularity is the minimum requirement.
- **Nonsingular indefinite, commuting.** The number-field reduction still works, but it now produces totally real points (nonzero coordinates, signs arbitrary in each embedding) rather than totally positive ones. Kraus's point (18+17 sqrt 2, 18-17 sqrt 2, -42) on the cubic, and his totally real sextic points on the quintic, become admissible. The invertible commuting quintic minimum C(5) then lies between 6 and 24 (four-copy realization), instead of D_c(5) >= 7. For n=4 the bound >= 4 survives, because the convexity argument shows the relevant cubic points are not even totally real.
- **Nonsingular indefinite, noncommuting, n=4, d=2.** The spectral criterion above is valid for any real t and any s>0. Dropping the conditions t>0, t^2>s gives an exact solution:

      X = [[34,0],[0,68]],  Y = [[5,-14],[-14,97]],  Z = [[-34,-17],[-17,102]],

  with X^4+Y^4=Z^4 and XY-YX=[[0,-476],[476,0]]. X and Y are positive definite, while det Z = -3757, so Z is indefinite. The spectral types are (t,s) = (-3,1), (3,8), (2,17), up to scaling and sign. The positive-definite case n=4, d=2 remains the first open case of Conjecture B, so this example shows that positivity is essential there. [search_indefinite_spectral.py](../search_indefinite_spectral.py) runs the sign-free search; with |t|<=25 and s<=60 it finds nothing for n=5 or n=6.

- **Nonsingular indefinite, noncommuting, every odd exponent in dimension 4.** A second counterexample complements Claude's quartic witness:

      X = [[2,0,0,0],[0,0,-2,0],[0,-2,0,0],[0,0,0,-2]]
      Y = [[-1,1,1,1],[1,1,1,-1],[1,1,-1,1],[1,-1,1,1]]
      Z = [[1,1,1,1],[1,1,-1,-1],[1,-1,-1,1],[1,-1,1,-1]]

  All three are symmetric integer matrices, with square 4I and trace zero (hence two eigenvalues +2 and two −2, determinant 16). They satisfy X+Y=Z and XY!=YX. For odd n, M^n=2^(n−1) M for M=X,Y,Z. Therefore the triple satisfies the Fermat equation for every odd n, violating the bound d>=n−1 for every odd n>=7 and disproving dimension-growth-to-infinity in the absence of both commutativity and positive definiteness. The exact identities are checked in [verify_indefinite.py](../verify_indefinite.py). The strengthened A excludes these examples by commutativity, B by positive definiteness.

In the scalar case positivity costs nothing: for odd n negative values reduce to positive ones, and for even n signs are irrelevant. For matrices, different eigenvalues can carry different signs. Strict positive definiteness rules this out, and in the commuting case it is exactly total positivity of the associated number-field point.

## Prior work and next targets
Barnett and Weitkamp (1961), Fermat conjecture for matrices, derive trace/determinant criteria for unrestricted 2x2 rational matrices: https://www.math.uaic.ro/~annalsmath/pdf-uri_anale/F1%281961%29/1%20F1%201961.pdf . The precise specialized symmetric-positive criterion and witness prior art still need checking. Chien and Meng (2021), doi:10.4134/BKMS.b200403, abstract reports some nonexistence classes involving symmetric rational matrices, but full hypotheses not yet retrieved. The broad reading of their abstract cannot exclude the exact cubic witnesses. Do not infer a conflict with the paper without full text. A 2026 computational blog has noncommuting symmetric examples which are indefinite (not admissible here): https://note.com/fumiaki2026/n/nf17beb7aa500?hl=en.

Priority target D(4)>=3 in the unrestricted case, equivalently exclusion of n=4 in dimension 2. The exact criterion gives a tractable arithmetic formulation but does not itself settle it. Next investigate local obstructions and rational points on the quartic-trace/square-condition variety, and extend exact search to n=6, d=3,4. None of the finite exclusions proves the conjecture.
