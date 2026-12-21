from fractions import Fraction

def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def cube(a):
    return mul(mul(a,a),a)
def verify(X,Y,Z):
    for m in (X,Y,Z):
        assert m[0][1]==m[1][0]
        assert m[0][0]>0 and m[0][0]*m[1][1]>m[0][1]**2
    assert [[x+y for x,y in zip(r,s)] for r,s in zip(cube(X),cube(Y))]==cube(Z)
    assert mul(X,Y)!=mul(Y,X)

verify([[57,-24],[-24,43]],[[32,9],[9,33]],[[65,-15],[-15,55]])
verify([[92455,8405],[8405,25215]],[[38130,18245],[18245,29110]],[[95302,11441],[11441,39178]])
print("Two noncommuting SPD cubic witnesses verified exactly.")
