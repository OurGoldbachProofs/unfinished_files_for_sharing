"""Finite sanity for RCI count contract; not evidence in the asymptotic regime."""
from math import isqrt
import json
MAX=2**23
N=2*MAX+2
P=bytearray(b'\1')*(N+1)
P[0]=P[1]=0
for q in range(2,isqrt(N)+1):
    if P[q]:
        o=q*q
        P[o::q]=b'\0'*((N-o)//q+1)
def depth(x,r):
    # Exact cutoff floor X^(1/r).
    lo,hi=0,1
    while hi**r<=x:hi*=2
    while hi-lo>1:
        m=(hi+lo)//2
        if m**r<=x:lo=m
        else:hi=m
    return lo
def mark(x,ps):
    R=bytearray(b'\1')*(x+1)
    for q in ps:
        o=(-x)%q
        R[o::q]=b'\0'*((x-o)//q+1)
    return R
def run(x):
    z=depth(x,8); y=depth(x,32)
    rz=mark(x,[q for q in range(2,z+1) if P[q]])
    ry=mark(x,[q for q in range(2,y+1) if P[q]])
    wc=mark(x,[q for q in range(2,102) if P[q]])
    out=dict(x=x,cutoffs=[y,z],D1=0,C1=0,D0annulus=0,D0fixed=0,T=0,c=0,twin_hits=0,annulus_hits=0,fixed_hits=0)
    for j in range(x+1):
        m=x+j; a=P[m+2]
        if rz[j]:
            out['D1']+=1;out['T']+=a
            if P[m]:
                out['twin_hits']+=a
            else:
                out['C1']+=1;out['c']+=a
        if ry[j] and not rz[j]:
            out['D0annulus']+=1;out['annulus_hits']+=a
        if wc[j]:
            out['D0fixed']+=1;out['fixed_hits']+=a
    assert out['T']==out['c']+out['twin_hits']
    from math import log
    L=log(x)
    out['log_C1_rate']=L*out['c']/out['C1']
    out['log_D0_fixed_rate']=L*out['fixed_hits']/out['D0fixed']
    out['log_D0_annulus_rate']=L*out['annulus_hits']/out['D0annulus']
    return out
print(json.dumps([run(2**i) for i in (16,18,20,22,23)],indent=2))

