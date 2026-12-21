# Matrix Fermat conjectures

A research project on dimension-dependent generalizations of Fermat's Last Theorem to rational symmetric matrices, including connections with Fermat curves over totally real number fields.

## Conjectures

Let $n\ge 3$ and $d\ge 1$ be integers, and let $X,Y,Z\in M_d(\mathbb Q)$. In each of the following three settings, we conjecture that

$$
X^n+Y^n=Z^n \quad\Longrightarrow\quad d\ge n-1.
$$

| Conjecture | Hypotheses on $X,Y,Z$ |
|---|---|
| **A. Commutative Matrix FLT** | Symmetric, invertible, pairwise commuting |
| **B. Matrix FLT (principal conjecture)** | Symmetric, positive definite |
| **C. Commutative positive-definite Matrix FLT** | Symmetric, positive definite, pairwise commuting |

All three specialize to classical Fermat's Last Theorem when $d=1$. Conjectures A and B each imply C; neither A nor B is known to imply the other.

Positive definiteness is strict, and condition B imposes **no commutativity assumption**. None of the conjectures requires entrywise positivity or positivity of all minors (matrix total positivity). The rational and integer formulations are equivalent by clearing denominators.

## Known results

Write $C(n)$, $D(n)$ and $D_{\rm c}(n)$ for the minimum solution dimensions in settings A, B and C, respectively, with minimum $\infty$ if no solution exists.

| Exponent $n$ | Target bound $n-1$ | A: $C(n)$ | B: $D(n)$ | C: $D_{\rm c}(n)$ |
|---:|---:|---:|---:|---:|
| 3 | 2 | **2** | **2** | **2** |
| 4 | 3 | **4** | $\ge 2$ | $\ge 4$ |
| 5 | 4 | $6\le C(5)\le 24$ | $\ge 2$ | $\ge 7$ |
| 6 | 5 | Open | Open | Open |
| 7 | 6 | $\ge 10$* | Open | $\ge 10$* |

Bold values are exact minima; the other entries are bounds or open cases. The septic bounds (asterisks) are reported in the literature and have not been independently audited in this project.

- **Cubics:** all three minima equal two, with explicit commuting and noncommuting positive-definite solutions.
- **Quartics:** the classification of quadratic and cubic points on the Fermat quartic, combined with real convexity, excludes nontrivial points over totally real fields of degree at most three. This gives the commuting lower bound of four. An explicit invertible symmetric triple attains it, proving $C(4)=4$. See the [quartic proof and construction](notes/quartic-commuting.md).
- **Quintics:** Kraus's results on totally real points imply $C(5)\ge 6$. A rational symmetric realization gives $C(5)\le 24$, while the classification of sextic points also gives $D_{\rm c}(5)\ge 7$.

None of the three conjectures is settled for general $n$.

## Example: a noncommuting cubic solution

The symmetric integer matrices

$$
X=\begin{pmatrix}57&-24\\-24&43\end{pmatrix},\qquad
Y=\begin{pmatrix}32&9\\9&33\end{pmatrix},\qquad
Z=\begin{pmatrix}65&-15\\-15&55\end{pmatrix}
$$

are positive definite and satisfy $X^3+Y^3=Z^3$, but $XY\ne YX$. Thus positive definiteness does not force commutativity.

Further examples include a commuting positive-definite cubic solution in dimension two and a commuting cubic solution with strictly positive integer entries in dimension three.

## Why the hypotheses matter

Symmetry and invertibility alone do not suffice: there is a noncommuting symmetric invertible quartic solution in dimension two, and a fixed dimension-four triple satisfying the equation for every odd exponent. The latter violates the proposed dimension bound for all odd $n\ge 7$.

Invertibility also cannot simply be omitted: the complementary singular projections $\operatorname{diag}(1,0)$ and $\operatorname{diag}(0,1)$ sum to $I_2$ and satisfy the equation at every exponent.

See the [exact counterexamples and verification](notes/research-background.md#why-b-requires-positive-definiteness-exact-counterexamples).

## Connection with number theory

A commuting symmetric rational solution generates a product of totally real number fields. In each factor, normalization by $Z$ yields a nontrivial point

$$
x^n+y^n=1.
$$

Positive definiteness implies that both normalized coordinates are positive under every real embedding. This is number-field total positivity, not a restriction on the matrix entries or minors.

Let $r(n)$ be the least degree of a totally real number field admitting such a nontrivial point, and $e(n)$ the corresponding minimum when both coordinates must be totally positive. The field reduction and a four-copy trace-form construction give

$$
r(n)\le C(n)\le 4r(n),\qquad
e(n)\le D_{\rm c}(n)\le 4e(n).
$$

Consequently, the corresponding number-field lower bounds imply the commuting matrix conjectures. In particular, the low-degree-point conjecture of Debarre and Klassen implies A for prime exponents. The noncommuting setting B is not covered by this reduction.

A stronger, exploratory conjecture for setting C is the genus bound

$$
e(n),\,D_{\rm c}(n)\ge \frac{(n-1)(n-2)}2+1.
$$

See the [dimension notes](notes/dimension-conjectures.md) and [convexity and genus notes](notes/convexity-and-genus-bound.md).

## Open problems

1. Resolve the first open case of B: quartics in dimension two.
2. Determine $D_{\rm c}(4)$ and $C(5)$ exactly.
3. Resolve the remaining small-dimensional cases for exponents five and six.
4. Establish general dimension bounds, even the weaker assertion that the minimum dimension tends to infinity with the exponent.
5. Investigate the stronger genus bound in the commuting positive-definite setting.

## Research notes and reproducibility

| Resource | Contents |
|---|---|
| [Dimension conjectures](notes/dimension-conjectures.md) | Arithmetic reductions, constructions and general bounds |
| [Commuting quartics](notes/quartic-commuting.md) | Low-degree point classification and the exact minimum $C(4)=4$ |
| [Noncommuting positive-definite matrices](notes/unrestricted-positive-definite.md) | Spectral criteria, necessary inequalities and finite searches |
| [Convexity and genus bounds](notes/convexity-and-genus-bound.md) | Totally positive Fermat points and stronger conjectures |
| [Detailed research background](notes/research-background.md) | Full examples, provenance, literature review and search details |

Exact integer-arithmetic verification (Python 3):

~~~sh
python3 verify.py
python3 verify_noncommuting.py
python3 verify_indefinite.py
python3 verify_quartic_commuting.py
~~~

The repository also contains [entry-based](search_unrestricted_entries.cpp) and [spectral-invariant](search_spectral_invariants.cpp) searches. Finite searches are evidence, not proofs of nonexistence over $\mathbb Q$.

## Selected references

- O. Debarre and M. Klassen, [Points of Low Degree on Smooth Plane Curves](https://arxiv.org/abs/alg-geom/9210004) (1994).
- D. K. Faddeev, *Dokl. Akad. Nauk SSSR* **134** (1960), 776–777 (low-degree points on the Fermat quartic).
- Y. Ishitsuka, T. Ito and T. Ohshita, [Explicit calculation of the mod 4 Galois representation associated with the Fermat quartic](https://arxiv.org/abs/1804.07109) (2020).
- A. Kraus, [Points totalement réels de la courbe $x^5+y^5+z^5=0$](https://doi.org/10.5802/jtnb.1328) (2025).
- M.-T. Chien and J. Meng, [Fermat's equation over 2-by-2 matrices](https://doi.org/10.4134/BKMS.b200403) (2021).

A fuller bibliography, including earlier work on matrix Fermat equations, appears in the [research background](notes/research-background.md#arithmetic-foundations-and-prior-literature). The precise priority of the matrix conjectures and constructions remains to be established.

