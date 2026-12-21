"""Exact verification of the December 2026 matrix Fermat witness."""
X = [[4105,6872,6379],[6872,16378,13247],[6379,13247,17851]]
Y = [[3147,5412,5424],[5412,12519,11580],[5424,11580,13599]]
Z = [[4662,7881,7437],[7881,18648,15540],[7437,15540,20313]]
A = [[1,1,2],[1,2,5],[2,5,2]]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def cube(a):
    return mul(mul(a,a),a)
def minors(a):
    x,y,z = a[0]
    u,v,w = a[1]
    r,s,t = a[2]
    return (x,x*v-y*u,x*(v*t-w*s)-y*(u*t-w*r)+z*(u*s-v*r))
for m in (X,Y,Z):
    assert m == [list(row) for row in zip(*m)]
    assert all(x>0 for row in m for x in row)
    assert all(x>0 for x in minors(m))
    assert mul(m,A)==mul(A,m)
    print(minors(m))
assert all(mul(a,b)==mul(b,a) for a,b in [(X,Y),(X,Z),(Y,Z)])
assert [[x+y for x,y in zip(a,b)] for a,b in zip(cube(X),cube(Y))]==cube(Z)
print("Verified.")
