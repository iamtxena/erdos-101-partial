#!/usr/bin/env python3
"""Exact stdlib-only check in Q(sqrt3) of the 44-point set S44 (projective plane) with 93 four-point lines.
Numbers are pairs (p,q)=p+q*sqrt3 of Fractions, so zero tests are exact.  Points [x,y,w]."""
from fractions import Fraction as Fr
from itertools import combinations
if not __debug__: raise SystemExit('refusing to run: python -O / PYTHONOPTIMIZE disables the assert-based checks')
n=lambda p,q=0:(Fr(p),Fr(q))
mul=lambda a,b:(a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0]); sub=lambda a,b:(a[0]-b[0],a[1]-b[1]); neg=lambda a:(-a[0],-a[1])
Z,ONE=n(0),n(1); h=n(Fr(1,2)); s=n(0,Fr(1,2)); u=n(0,Fr(1,3)); v=n(0,Fr(1,6))
a=n(Fr(1,2),Fr(-1,6)); b=n(Fr(1,2),Fr(1,6))
def d4(x,y): return {(X,Y) for p,q in((x,y),(y,x)) for X in(p,neg(p)) for Y in(q,neg(q))}
fam={'12-gon axis (1,0)':d4(ONE,Z),'12-gon (sqrt3/2,1/2)':d4(s,h),'(1/sqrt3,0)':d4(u,Z),'(1/2,1/(2sqrt3))':d4(h,v),
     '(a,b)':d4(a,b),'(a,a)':d4(a,a),'(b,b)':d4(b,b)}
P=[(x,y,ONE) for o in fam.values() for x,y in sorted(o)]
t=n(2,-1); P+=[(ONE,t,Z),(ONE,neg(t),Z),(t,ONE,Z),(neg(t),ONE,Z)]     # directions 15,-15,75,-75 degrees
def cross(p,q): return tuple(sub(mul(p[i],q[j]),mul(p[j],q[i])) for i,j in((1,2),(2,0),(0,1)))
def on(L,p):
    r=[mul(x,y) for x,y in zip(L,p)]; return sum(x[0] for x in r)==0 and sum(x[1] for x in r)==0
def spectrum(P):
    S=set()
    for p,q in combinations(P,2):
        L=cross(p,q); assert any(c!=Z for c in L),'repeated point'
        S.add(frozenset(i for i,r in enumerate(P) if on(L,r)))
    sp={}
    for l in S: sp[len(l)]=sp.get(len(l),0)+1
    assert sum(k*(k-1)//2*c for k,c in sp.items())==len(P)*(len(P)-1)//2
    return dict(sorted(sp.items()))
if __name__=='__main__':
    print({k:len(o) for k,o in fam.items()},'+ 4 at infinity'); assert len(P)==44
    sp=spectrum(P); print('S44',sp); assert max(sp)==4 and sp[4]==93
    # affine model: [x,y,w] -> [x,y,w+(x+5y)/20]; the new w must be nonzero at every point
    A=[(p[0],p[1],(p[2][0]+(p[0][0]+5*p[1][0])/20,p[2][1]+(p[0][1]+5*p[1][1])/20)) for p in P]
    assert all(p[2]!=Z for p in A); assert spectrum(A)==sp; print('all 44 points affine after a projective map: OK\nALL OK')
