#!/usr/bin/env python3
"""Exact, stdlib-only verifier, independent of the search code.
Witness: points of P^2(K), K=Q[x]/(f); each coordinate is an integer polynomial in x.
Checks: f monic, irreducible-or-not is irrelevant because we certify zero-ness as follows:
 a value g(x) is certified ZERO if f | g (exact); NONZERO if an exact rational interval evaluation at
 one fixed real root of f excludes 0. Anything undecided => FAIL. So every incidence and every
 non-incidence is proved at an explicit real root, i.e. for a real point set.
Points are homogeneous [x,y,w] with w != 0 checked, i.e. the real affine point (x/w,y/w).
Then: n distinct points, no line with >=5 points, number of lines with exactly 4 == t4."""
import json,sys,glob,os
from fractions import Fraction as Fr
from itertools import combinations
if not __debug__: raise SystemExit('refusing to run: python -O / PYTHONOPTIMIZE disables the assert-based checks')
BITS=400
def red(a,f):
    a=list(a);d=len(f)-1
    for i in range(len(a)-1,d-1,-1):
        c=a[i]
        if c:
            for j in range(d+1): a[i-d+j]-=c*f[j]
    return (a+[0]*d)[:d]
def mul(a,b,f):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return red(r,f)
def feval(f,x):
    v=Fr(0)
    for c in reversed(f): v=v*x+c
    return v
def realroot(f):
    """dyadic [lo,lo+1]/2^BITS containing a real root, by sign change on a grid then bisection"""
    B=sum(map(abs,f))+1; g=[Fr(i,16)+Fr(1,1000003) for i in range(-16*B,16*B+1)]
    pv=feval(f,g[0])
    for a,b in zip(g,g[1:]):
        w=feval(f,b)
        if pv*w<0:
            S=1<<BITS; lo=(a*S).__floor__(); hi=(b*S).__ceil__(); d=len(f)-1
            ev=lambda t:sum(c*t**i*S**(d-i) for i,c in enumerate(f))
            sl=ev(lo)
            assert sl*ev(hi)<0
            while hi-lo>1:
                m=(lo+hi)//2; e=ev(m)
                if e==0: return m,m
                if (e<0)==(sl<0): lo=m
                else: hi=m
            return lo,hi
        pv=w
    raise SystemExit('no real root')
def check(fn):
    w=json.load(open(fn)); f=w['minpoly_low_to_high']; P=w['points']; n=w['n']; d=len(f)-1
    assert f[-1]==1 and all(type(x) is int for x in f) and len(P)==n and all(len(p)==3 and all(len(c)==d and all(type(x) is int for x in c) for c in p) for p in P)
    lo,hi=realroot(f); S=1<<BITS
    # intervals for powers of the root, scaled by S
    pw=[(S,S)]
    for i in range(1,d):
        c=[a*b for a in pw[-1] for b in (lo,hi)]; pw.append((min(c)//S,max(c)//S+1))
    def zero(g):
        if not any(g): return True
        a=sum(c*(p[0] if c>0 else p[1]) for c,p in zip(g,pw)); b=sum(c*(p[1] if c>0 else p[0]) for c,p in zip(g,pw))
        if a>0 or b<0: return False
        raise SystemExit(f'{fn}: undecided sign')
    sub=lambda a,b:[x-y for x,y in zip(a,b)]
    def cross(u,v):
        return [sub(mul(u[1],v[2],f),mul(u[2],v[1],f)),sub(mul(u[2],v[0],f),mul(u[0],v[2],f)),sub(mul(u[0],v[1],f),mul(u[1],v[0],f))]
    assert all(not zero(p[2]) for p in P),'point at infinity'
    for i,j in combinations(range(n),2):
        assert not all(zero(c) for c in cross(P[i],P[j])),'coincident points'
    done=set(); t={}
    for i,j in combinations(range(n),2):
        if (i,j) in done: continue
        L=cross(P[i],P[j])
        assert not all([zero(c) for c in L]),'coincident points'
        on=[]
        for k in range(n):
            s=[0]*d
            for a,b in zip(L,P[k]): s=[x+y for x,y in zip(s,mul(a,b,f))]
            if zero(s): on.append(k)
        assert i in on and j in on
        done.update(combinations(on,2)); t[len(on)]=t.get(len(on),0)+1
    assert max(t)<=4,f'{fn}: {max(t)} collinear points'
    assert t.get(4,0)==w['t4'],f"{fn}: t4={t.get(4)} claimed {w['t4']}"
    assert sum(c*k*(k-1)//2 for k,c in t.items())==n*(n-1)//2
    return n,w['t4'],t
if __name__=='__main__':
    if '--self-test' in sys.argv:
        import subprocess
        r=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'test_verify.py')])
        sys.exit(r.returncode)
    fs=sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'witnesses','*.json')))
    if not fs: sys.exit('no witnesses')
    from multiprocessing import Pool
    with Pool(8) as p:
        bl=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'baseline.json')))['table']; imp=[]; ns=[]
        for n,t4,t in p.imap(check,fs):
            ns.append(n); m=bl[str(n)]['max']; imp+=[n]*(t4>m)
            print(f'OK n={n} t4={t4} baseline={m} {"IMPROVES" if t4>m else ""} line-spectrum={dict(sorted(t.items()))}',flush=True)
    if not sys.argv[1:]:
        if ns!=list(range(21,61)): sys.exit(f'witness set incomplete: {ns}')
        import subprocess
        for sc in ('fano36.py','square44.py'):   # closed-form constructions, separate exact code
            r=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),sc)],capture_output=True,text=True)
            if r.returncode or not r.stdout.rstrip().endswith('ALL OK'): sys.exit(f'{sc} FAILED\n{r.stdout}{r.stderr}')
            print('OK',sc)
    print('improved n:',imp)
    print('ALL VERIFIED',len(fs))
