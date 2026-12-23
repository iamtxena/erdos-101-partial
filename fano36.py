#!/usr/bin/env python3
"""Exact check in Z[zeta], zeta=exp(2 pi i/7), stdlib only; independent of all search files and of verify.py.
S36 = {0} u {z^a+z^b : a<b} u {-(z^a+z^b+z^c)/2 : {a,b,c} a translate of {1,2,4} or {3,5,6}}   (all scaled by 2 below).
Collinearity of p,q,r in C <=> det[p,pbar,1;q,qbar,1;r,rbar,1]=0; an element of Z[zeta] is a length-7 vector
modulo (1,...,1), so every zero test is exact.  Group: z->z^u (units), times rotation = AGL(1,7), order 42."""
from itertools import combinations
if not __debug__: raise SystemExit('refusing to run: python -O / PYTHONOPTIMIZE disables the assert-based checks')
def red(v): return tuple(x-v[6] for x in v[:6])
def vec(d,m=1):
    v=[0]*7
    for a in d: v[a%7]+=m
    return red(v)
def mul(x,y):
    r=[0]*7
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y): r[(i+j)%7]+=a*b
    return red(r)
def act(x,u,t):              # zeta -> zeta^u, then multiply by zeta^t
    r=[0]*7
    for i,a in enumerate(x): r[(u*i+t)%7]+=a
    return red(r)
bar=lambda x:act(x,-1,0); sub=lambda x,y:tuple(a-b for a,b in zip(x,y))
def col(p,q,r):
    a,b=sub(q,p),sub(r,p); return mul(a,bar(b))==mul(bar(a),b)
O={(0,)*6:'0'}
E={vec(s,2):'e%d%d'%s for s in combinations(range(7),2)}
F1={vec([(a+t)%7 for a in (1,2,4)],-1):'f%d'%t for t in range(7)}
F2={vec([(a+t)%7 for a in (3,5,6)],-1):'g%d'%t for t in range(7)}
def spectrum(name):
    P=sorted(name); L=set()
    for p,q in combinations(P,2): L.add(frozenset(r for r in P if r in(p,q) or col(p,q,r)))
    sp={}
    for l in L: sp[len(l)]=sp.get(len(l),0)+1
    return P,L,dict(sorted(sp.items()))
N={**O,**E,**F1,**F2}; assert len(N)==36
P,L,sp=spectrum(N); assert sp=={2:210,4:70}; print('S36',len(P),sp)
for D in (F1,F2):
    M={**O,**E,**D}; _,_,s=spectrum(M); assert len(M)==29 and s=={2:112,4:49}; print('S29',s)
G=[(u,t) for u in range(1,7) for t in range(7)]
assert all({act(p,u,t) for p in P}==set(P) for u,t in G); print('AGL(1,7) preserves S36: OK')
R={l for l in L if len(l)==4}
while R:
    l=min(R,key=lambda l:sorted(N[p] for p in l)); o={frozenset(act(p,u,t) for p in l) for u,t in G}; assert o<=R; R-=o
    print('line orbit size',len(o),'rep',sorted(N[p] for p in l))
for l in ():pass
print('ALL OK')
