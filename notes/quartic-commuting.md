# Exact quartic commuting minimum: C(4)=4 (2026-12-20)

Here C(n) is the minimum size of pairwise commuting, invertible, symmetric rational matrices satisfying X^n+Y^n=Z^n. This is the minimum for Conjecture A. The positive-definite commuting minimum D_c(n) (Conjecture C) is a separate quantity.

**Theorem.** C(4)=4, and D_c(4)>=4. Every degree-three point on the Fermat quartic F_4: x^4+y^4=z^4 has residue field of signature (1,1). There are no nontrivial points over totally real fields of degree at most three.

The lower bound reconstructs Faddeev's classical low-degree classification using Gemini's divisor-class argument, audited by ChatGPT against the published Jacobian basis. The exact dimension-four matrix construction is a separate explicit deduction. We do not claim originality for the classical classification or establish priority for the matrix formulation.

## 1. Arithmetic input and divisor classes

The only external arithmetic inputs needed are Fermat's classical exponent-four theorem (the only rational points are the four coordinate-axis points) and the rational Jacobian computation by Ishitsuka–Ito–Ohshita, [arXiv:1804.07109v4, Appendix A.1](https://arxiv.org/pdf/1804.07109v4).

Write B0=[1:0:1], B2=[-1:0:1], A0=[0:1:1], A2=[0:-1:1]. The cited appendix gives the explicit isomorphism J(Q)=(Z/4)^2 x Z/2 with basis

- u=[A2-B0],
- v=[B2-B0],
- w=[A0+B0-A2-B2].

This follows from their e2, e4, and 2e1+2e3 basis and the stated equality 2e1+2e3=[A0+B0-A2-B2]. In particular |J(Q)|=32. Their Theorem 6.5 concerns the larger cyclotomic field; the rational result is in Appendix A.1.

Use B0 to identify Pic^m(F_4)(Q) with J(Q) by subtracting m B0; since B0 is rational the classes have rational divisor representatives. By adjunction the canonical class K is a line section, hence K~4B0 (the hyperflex tangent at B0 is x=z); similarly for the other three rational points.

The coordinates of the four rational point classes (after subtracting B0) are B0=(0,0,0), B2=(0,1,0), A2=(1,0,0), A0=(1,1,1).

There are six explicit degree-two rational divisors:
- DA and DB are the residual pairs on x=0 and y=0 after subtracting the two rational points on those lines. Their points have field Q(i).
- Q_{++}, Q_{+-}, Q_{-+}, Q_{--} are the residual pairs on x+y=z, x-y=z, -x+y=z, -x-y=z respectively. For x+y=z the two points are (theta,1-theta,1) and its conjugate, where theta=(1+sqrt(-7))/2. The other lines follow by sign changes. In particular these are nontrivial points and have field Q(sqrt(-7)). Substituting theta^2=theta-2 gives theta^4=2-3theta and the fourth powers sum to 1.

For a pair on a line through rational points R,S, its class after subtracting 2B0 is minus the sum of the classes of R,S (because the full line section is canonical). Thus

| Pair | Coordinates |
|---|---|
| DA | (2,3,1) |
| DB | (0,3,0) |
| Q++ | (3,3,1) |
| Q+- | (3,0,0) |
| Q-+ | (3,2,1) |
| Q-- | (3,3,0) |

## 2. Degree-three classification

For any effective rational divisor D of degree 3, Riemann–Roch gives l(D)=1+l(K-D). The divisor class K-D has degree 1, so either l(K-D)=0 (rigid) or K-D is equivalent to a unique rational point R (moving). In the moving case l(D)=2 and D+R is a rational canonical divisor, therefore exactly the intersection with a rational line through R. There are four moving classes, with coordinates (0,0,0), (0,3,0), (3,0,0), (3,3,1), respectively.

Each of the 28 other classes has a reducible effective rational representative, as shown in the following table. All arithmetic is in (Z/4)^2 x Z/2. Each of these representatives is a sum of three rational points (possibly repeated), or a quadratic pair and one rational point.

| (a,b) | c=0 | c=1 |
|---|---|---|
| (0,0) | 3B0 (moving) | Q-- + A0 |
| (0,1) | 2B0 + B2 | Q+- + A0 |
| (0,2) | B0 + 2B2 | Q-+ + A2 |
| (0,3) | 3B2 (moving) | Q++ + A2 |
| (1,0) | 2B0 + A2 | DB + A0 |
| (1,1) | B0 + B2 + A2 | 2B0 + A0 |
| (1,2) | 2B2 + A2 | B0 + B2 + A0 |
| (1,3) | DB + A2 | 2B2 + A0 |
| (2,0) | B0 + 2A2 | DA + B2 |
| (2,1) | B2 + 2A2 | B0 + A0 + A2 |
| (2,2) | B0 + 2A0 | B2 + A0 + A2 |
| (2,3) | B2 + 2A0 | DA + B0 |
| (3,0) | 3A2 (moving) | Q++ + B2 |
| (3,1) | Q+- + B2 | A0 + 2A2 |
| (3,2) | 2A0 + A2 | Q-+ + B0 |
| (3,3) | Q-- + B0 | 3A0 (moving) |

The coverage can also be verified by summing all three-point multisets and pair-plus-point combinations, as done by [verify_quartic_commuting.py](../verify_quartic_commuting.py). In a rigid class l(D)=1, so the effective representative is unique; it cannot be an irreducible degree-three closed point. Therefore any degree-three closed point belongs to a moving class and is the residual intersection of a rational line through one of the four rational points.

For a quadratic point Q, apply the same argument to the divisor Q+Q^sigma+B0. In a rigid class its conjugate pair must be one of the six listed pairs, by uniqueness. In a moving class Q+Q^sigma+B0+R is a rational line section. If R=B0, the line must be tangent to B0 and has intersection divisor 4B0, impossible. Otherwise the line is the secant through the two rational points and its residual pair is one of the six listed. This recovers the quadratic classification (the eight nontrivial points over Q(sqrt(-7)) and four nonrational axis points over Q(i)).

## 3. Real signature and matrix lower bound

The real Fermat quartic has no point with z=0, hence is the affine strictly convex oval x^4+y^4=1. Any real line meets it in at most two distinct points. A rational line containing a rational point and a degree-three residual orbit can therefore contain at most one real member of that orbit. Since a cubic number field has at least one real embedding, the signature is exactly (1,1), not (3,0). In particular, no nontrivial point of degree at most three is totally real (and the rational trivial points remain).

If X,Y,Z are commuting symmetric invertible rational matrices of size d, the algebra Q[X,Y,Z] is commutative and reduced, by simultaneous real diagonalization, so is a product of totally real number fields. Each factor acts faithfully on a nonzero rational subspace of dimension at least its degree, and thus each degree is at most d. The projected elements x,y,z are all nonzero (the matrix inverses lie in the algebra by Cayley–Hamilton). The normalized point (x/z,y/z) is a nontrivial Fermat point over a totally real field of degree at most d. The preceding classification implies d>=4. This proves C(4)>=4 without any signs imposed on the matrices, and hence also D_c(4)>=4.

## 4. Explicit upper bound and exact minimum

Set

    A = [[15,12],[12,-15]]
    B = [[22,34],[34,-22]]

Then A^2=369I_2 and B^2=1640I_2. These constants arise from the Pythagorean triple (9,40,41): 369=9*41, 1640=40*41. Both are sums of two integer squares; 9^2+40^2=41^2.

Use Kronecker products:

    X = A ⊗ I_2 = [[15,0,12,0],[0,15,0,12],[12,0,-15,0],[0,12,0,-15]]
    Y = I_2 ⊗ B = [[22,34,0,0],[34,-22,0,0],[0,0,22,34],[0,0,34,-22]]
    Z = 41 I_4

The factors commute, the matrices are integer symmetric, and X^2=369I_4, Y^2=1640I_4, so all are invertible. The identity 369^2+1640^2=41^4 proves X^4+Y^4=Z^4. X and Y are indefinite; this is not a positive-definite witness.

Combining both bounds proves C(4)=4. It also gives r(4)=4 for the minimum totally real degree (alternatively x=sqrt(9/41), y=sqrt(40/41)), but D_c(4)=4 remains open in this research record. The unrestricted SPD size-two problem is unaffected.

## References and attribution

- Faddeev, Dokl. Akad. Nauk SSSR 134 (1960), 776–777 (classical low-degree classification; the rational Jacobian order was claimed without proof).
- Debarre–Klassen, [Points of Low Degree on Smooth Plane Curves](https://arxiv.org/abs/alg-geom/9210004), Section 6, explicitly records Faddeev's quadratic/cubic classification.
- Ishitsuka–Ito–Ohshita, [Explicit calculation of the mod 4 Galois representation associated with the Fermat quartic](https://arxiv.org/abs/1804.07109), International Journal of Number Theory (2020), DOI 10.1142/S1793042120500451, Appendix A.1 and Remark A.1 (published rational Jacobian basis and historical gap).
- Aigner, Jahresber. Deutsch. Math.-Ver. 43 (1934), 226–229 (nontrivial quadratic points).

We use the published Jacobian result, not a new proof of its order. The finite class enumeration is exact; it is not a bounded numerical search for Fermat points. The matrix witness was checked in exact integer arithmetic. Priority for the explicit matrix minimum has not been exhaustively established.
