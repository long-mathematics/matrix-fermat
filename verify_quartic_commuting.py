"""Exact checks supporting C(4)=4.

The divisor-class coordinate computation uses the published Jacobian basis
in Ishitsuka–Ito–Ohshita, arXiv:1804.07109v4, Appendix A.1.
See notes/quartic-commuting.md for the geometric argument.
"""
from itertools import combinations_with_replacement, product

MODULI = (4, 4, 2)
def add_classes(*classes):
    return tuple(sum(col) % m for col, m in zip(zip(*classes), MODULI))

points = {"B0": (0,0,0), "B2": (0,1,0), "A2": (1,0,0), "A0": (1,1,1)}
pairs = {}
for name, r, s in [
    ("DA","A0","A2"), ("DB","B0","B2"),
    ("Q++","B0","A0"), ("Q+-","B0","A2"),
    ("Q-+","B2","A0"), ("Q--","B2","A2"),
]:
    pairs[name] = tuple(-a % m for a, m in zip(add_classes(points[r], points[s]), MODULI))

assert pairs == {
    "DA": (2,3,1), "DB": (0,3,0), "Q++": (3,3,1),
    "Q+-": (3,0,0), "Q-+": (3,2,1), "Q--": (3,3,0)
}
reps = {}
for triple in combinations_with_replacement(points, 3):
    reps[add_classes(*(points[p] for p in triple))] = triple
for q, p in product(pairs, points):
    reps[add_classes(pairs[q], points[p])] = (q,p)
assert set(reps) == set(product(range(4), range(4), range(2)))
moving = {tuple(-a % m for a, m in zip(v, MODULI)) for v in points.values()}
assert moving == {(0,0,0), (0,3,0), (3,0,0), (3,3,1)}
assert len(set(reps) - moving) == 28
print("All 32 degree-three divisor classes represented; 28 rigid classes.")

def mul(A, B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(A, B):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]
def scalar(k):
    return [[k if i == j else 0 for j in range(4)] for i in range(4)]
def fourth(A):
    A2 = mul(A,A)
    return mul(A2,A2)

X = [[15,0,12,0],[0,15,0,12],[12,0,-15,0],[0,12,0,-15]]
Y = [[22,34,0,0],[34,-22,0,0],[0,0,22,34],[0,0,34,-22]]
Z = scalar(41)
for M in (X,Y,Z):
    assert M == [list(row) for row in zip(*M)]
assert mul(X,X) == scalar(369)   # invertible: X^-1 = X/369
assert mul(Y,Y) == scalar(1640)  # invertible: Y^-1 = Y/1640
assert mul(Z,Z) == scalar(41**2)
assert all(mul(A,B)==mul(B,A) for A,B in ((X,Y),(X,Z),(Y,Z)))
assert add(fourth(X),fourth(Y)) == fourth(Z)
assert X[0][0] > 0 and X[2][2] < 0
assert Y[0][0] > 0 and Y[1][1] < 0
print("Commuting invertible dimension-four quartic witness verified exactly.")
