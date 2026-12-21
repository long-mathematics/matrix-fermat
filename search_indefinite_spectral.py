# Usage: python3 search_indefinite_spectral.py n T S  (traces |t|<=T, spectral parameter 1<=s<=S)
# Noncommuting nonsingular symmetric 2x2 rational solutions of X^n+Y^n=Z^n, definiteness dropped.
# M=(tI+V)/2, V^2=sI; (t+sqrt s)^n = A + B sqrt s. Criterion (repo notes, valid for any real t, s>0):
# A_X+A_Y=A_Z and H=4 L_X L_Y-(L_Z-L_X-L_Y)^2 a positive square, L=s B^2.
import sys, math, itertools
from collections import defaultdict
n=int(sys.argv[1]); T=int(sys.argv[2]); S=int(sys.argv[3])
def AB(t,s):
    A=sum(math.comb(n,2*k)*t**(n-2*k)*s**k for k in range(n//2+1))
    B=sum(math.comb(n,2*k+1)*t**(n-2*k-1)*s**k for k in range((n-1)//2+1))
    return A,B
two=set(a*a+b*b for a in range(int(S**.5)+1) for b in range(int(S**.5)+1))
types=[(t,s) for t in range(-T,T+1) for s in range(1,S+1) if s in two and t*t!=s]
byA=defaultdict(list)
for t,s in types:
    A,B=AB(t,s)
    if B: byA[A].append((t,s,s*B*B))
def issq(h): r=math.isqrt(h); return r*r==h
found=0
for (tx,sx) in types:
    Ax,Bx=AB(tx,sx); Lx=sx*Bx*Bx
    if not Bx: continue
    for (ty,sy) in types:
        if (ty,sy)<(tx,sx): continue
        Ay,By=AB(ty,sy); Ly=sy*By*By
        if not By: continue
        for (tz,sz,Lz) in byA.get(Ax+Ay,[]):
            H=4*Lx*Ly-(Lz-Lx-Ly)**2
            if H>0 and issq(H):
                pd=all(t>0 and t*t>s for t,s in((tx,sx),(ty,sy),(tz,sz)))
                print('n',n,'X',(tx,sx),'Y',(ty,sy),'Z',(tz,sz),'PD' if pd else 'indefinite'); found+=1
                if found>=4: sys.exit()
print('none in range')
