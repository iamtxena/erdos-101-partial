#!/usr/bin/env python3
"""negative controls: verify.check must reject tampered witnesses"""
import json,copy,os,tempfile,verify
if not __debug__: raise SystemExit('refusing to run: python -O / PYTHONOPTIMIZE disables the assert-based checks')
here=os.path.dirname(os.path.abspath(__file__)); w=json.load(open(here+'/witnesses/29.json'))
def bad(m):
    v=copy.deepcopy(w); m(v); f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(v,f); f.close()
    try: verify.check(f.name); return False
    except (AssertionError,SystemExit) as e: print('  rejected:',str(e)[-60:]); return True
    finally: os.unlink(f.name)
def m1(v): v['points'][3][0][0]+=1
def m2(v): v['points'][3]=[[2*c for c in a] for a in v['points'][5]]
def m3(v): v['t4']+=1
def m4(v): v['points'][0][2]=[0]*len(v['points'][0][2])
def m5(v): # 5th point on an existing pair's line: sum of two points lies on it; do it to a rich line
    P=v['points']; import itertools
    v['points']=P[:]; v['n']+=3
    for k in (1,2,3): v['points'].append([[x+k*y for x,y in zip(a,b)] for a,b in zip(P[0],P[1])])
def m6(v): # coincident points on a 4-point line: (0,0),(1,0),(2,0),(2,0) with claimed t4=1
    v['minpoly_low_to_high']=[0,1]; v['n']=4; v['t4']=1
    v['points']=[[[0],[0],[1]],[[1],[0],[1]],[[2],[0],[1]],[[2],[0],[1]]]
assert verify.check(here+'/witnesses/29.json')[1]==w['t4']
assert all([bad(m) for m in (m1,m2,m3,m4,m5,m6)]); print('negative controls OK')
