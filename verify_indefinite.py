"""Exact checks showing why invertibility is needed in A and strict positivity in B.

1. Semidefinite matrices give a trivial 2x2 solution for every exponent n.
2. A noncommuting, nonsingular, indefinite 2x2 integer solution of X^4 + Y^4 = Z^4.
   Here X and Y are positive definite and Z is indefinite (det Z < 0). The
   positive-definite case n=4, d=2 of Conjecture B is still open.
3. A fixed noncommuting, nonsingular, symmetric 4x4 triple works for every odd n.
"""

def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

def power(a, n):
    r = [[1, 0], [0, 1]]
    for _ in range(n):
        r = mul(r, a)
    return r

def add(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]

def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]

# 1. Orthogonal projections: diag(1,0)^n + diag(0,1)^n = I^n for every n.
P, Q, I = [[1, 0], [0, 0]], [[0, 0], [0, 1]], [[1, 0], [0, 1]]
for n in range(3, 20):
    assert add(power(P, n), power(Q, n)) == power(I, n)

# 2. Indefinite quartic witness, from the spectral criterion in
#    notes/unrestricted-positive-definite.md with the sign conditions removed:
#    spectral types (t,s) = (-3,1), (3,8), (2,17) up to scaling and sign.
X = [[34, 0], [0, 68]]
Y = [[5, -14], [-14, 97]]
Z = [[-34, -17], [-17, 102]]
for m in (X, Y, Z):
    assert m[0][1] == m[1][0]
assert X[0][0] > 0 and det(X) > 0          # positive definite
assert Y[0][0] > 0 and det(Y) > 0          # positive definite
assert det(Z) == -3757                      # indefinite, nonsingular
assert add(power(X, 4), power(Y, 4)) == power(Z, 4)
assert mul(X, Y) != mul(Y, X)
print("Semidefinite trivial solutions and the indefinite quartic witness verified exactly.")

# 3. Odd-exponent counterexample. The square and sum identities prove
#    X^n + Y^n = Z^n for every odd n, not merely the tested exponents.
X = [[2,0,0,0],[0,0,-2,0],[0,-2,0,0],[0,0,0,-2]]
Y = [[-1,1,1,1],[1,1,1,-1],[1,1,-1,1],[1,-1,1,1]]
Z = [[1,1,1,1],[1,1,-1,-1],[1,-1,-1,1],[1,-1,1,-1]]
four_I = [[4 if i == j else 0 for j in range(4)] for i in range(4)]
for m in (X,Y,Z):
    assert m == [list(row) for row in zip(*m)]
    assert mul(m,m) == four_I  # inverse is m/4
    assert sum(m[i][i] for i in range(4)) == 0  # eigenvalues +2,+2,-2,-2
assert add(X,Y) == Z
assert mul(X,Y) != mul(Y,X)
print("Fixed nonsingular symmetric noncommuting triple for every odd exponent verified.")
