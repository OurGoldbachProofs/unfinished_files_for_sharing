"""R84b real-list test, X=2^21. Exact beta=0; second table numerical.
Python 3, NumPy; no packages or code downloaded. py -3 -B round84/lead/prime_rows.py
Optional --csv writes prime_rows.csv in this directory with individual exact rows.
"""
from fractions import Fraction as F
from math import log,isqrt
from pathlib import Path
import csv,sys
import numpy as np
assert __debug__
X=1<<21
L=log(X)
S2=1.320323631693739 # only used for the rounded integral diagnostic
pr=np.ones(2*X+1,dtype=bool);pr[:2]=False
for i in range(2,isqrt(2*X)+1):
    if pr[i]:pr[i*i::i]=False
allp=np.flatnonzero(pr)
def primes(a,b):
    return allp[allp.searchsorted(a,'right'):allp.searchsorted(b,'right')]
def lists():
    # Genuine unequal two-prime products and the prime term. X^a tested exactly.
    bands=[[] for _ in range(3)]
    Z=[X**j for j in (161,170,206,460)]
    for x in primes(0,isqrt(2*X)):
        p=int(x); v=p**1000
        if v<=Z[0] or Z[1]<v<=Z[2]:continue
        idx=0 if v<=Z[1] else 1 if v<=Z[3] else 2
        bands[idx].append(p*primes(max(p,X//p),2*X//p))
    return [primes(X,2*X)]+[np.concatenate(b) for b in bands]
V=lists()
names=['P','low','mid','bal']
weights=[-1,.5,.5,1]
assert len(np.unique(np.concatenate(V)))==sum(map(len,V))
assert min(map(len,V))>0
Q=[int(p) for p in primes(0,isqrt(X)) if X<(8*int(p))**2 and (4*int(p))**2<=X]
print('X',X,'counts',dict(zip(names,map(len,V))),'Q',Q)
def subgroups(p):
    ds=[d for d in range(1,p) if (p-1)%d==0]
    H={d:np.array(sorted({pow(i,d,p) for i in range(1,p)})) for d in ds}
    assert all(len(h)*d==p-1 for d,h in H.items())
    return H
def orders(T,H,p,exact):
    # T indexed by the additive twist (read at 2*z).
    ans={}
    for d,h in H.items():
        j=2*h%p
        a=F(sum(int(T[t]) for t in j),len(j)) if exact else T[j].mean()
        ans[d]=a-sum(ans[k] for k in ans if d%k==0)
    e=sum(ans[k] for k in ans if (p-1)%(2*k)==0)
    tot=sum(ans.values())
    target=F(int(T[2])+int(T[-2]),2) if exact else (T[2]+T[-2])/2
    if exact: assert tot==int(T[2]) and e==target
    else: assert abs(e-target)+abs(tot-T[2])<1e-10
    # All directed products have nonprincipal factors on both sides.
    # "even" and "odd" exclude order 1, as do "low", "high" and "evenhi".
    return [tot,ans[1],e-ans[1],tot-e,
            sum(ans[k] for k in ans if 1<k and k**4<=p**3),
            sum(ans[k] for k in ans if k**4>p**3),
            sum(ans[k] for k in ans if k**4>p**3 and (p-1)%(2*k)==0)]
labels=['total','diag','even','odd','low','high','evenhi']
def exactrow(p,H):
    A=[]
    for v in V:
        b=np.bincount(v%p,minlength=p).astype(np.int64)
        b[0]=0
        t=(p-1)*b-b.sum();t[0]=0
        assert int(abs(t).max())<10**7
        A.append(t)
    F0=[]
    for c in A:
        Z=[int(np.dot(np.roll(A[0],-i),c))*p for i in range(p)]
        row=orders(Z,H,p,True)
        F0.append([x/(p-1)**2 for x in row])
    assert F0[0][3]==0
    F0.append([(-2*z[0]+z[1]+z[2]+2*z[3])/2 for z in zip(*F0)])
    return F0
# Accumulate residue power moments once; center n around 3X/2 so |phase|<=pi.
def moments(p,deg=34):
    T=[]
    for v in V:
        r=v%p
        a=np.ones_like(v,dtype=float)
        s=v*(1./X)-1.5
        rows=[]
        for _ in range(deg+1):
            rows.append(np.bincount(r,weights=a,minlength=p));a*=s
        T.append(np.stack(rows))
    return np.stack(T)
def state(p,H,M,k):
    t,w=np.polynomial.legendre.leggauss(k)
    # positive nodes only: negative nodes contribute the conjugate.
    t=t[k//2:];w=w[k//2:]*2
    tm=np.ones((len(t),M.shape[1]),dtype=complex)
    for j in range(1,M.shape[1]):tm[:,j]=tm[:,j-1]*(2j*np.pi*t)/j
    x=np.einsum('tj,njp->ntp',tm,M)
    qfac=(L**2*p/(S2*X**2))*w*np.exp((-4j*np.pi/X)*t)
    A=x.copy();A[:,:,0]=0
    A[:,:,1:]-=A[:,:,1:].mean(axis=2)[:,:,None]
    def corr(v):
        h=np.fft.fft(v,axis=2)
        a=np.fft.ifft(h[0:1]*h.conj(),axis=2)
        return np.einsum('ntp,t->np',a,qfac).real
    full=corr(x)[:,2]-(x.sum(axis=2).conj()@(x[0].sum(axis=1)*qfac/p)).real
    vals=corr(A)
    ret=np.array([orders(T,H,p,False) for T in vals])
    assert abs(ret[0,3])<=4*np.pi*L**2*len(V[0])/(S2*X**2)
    out=np.column_stack((full,ret))
    return np.vstack((out,weights@out))
total=np.zeros((5,8));err=0.;audit=[]
for p in Q:
    H=subgroups(p)
    rows=exactrow(p,H)
    audit.extend([[p,n,*map(str,r)] for n,r in zip(names+['fprime'],rows)])
    if p in (Q[0],Q[-1]):
        for j in (0,4):
            print('exact',p,(names+['fprime'])[j],dict(zip(labels,map(str,rows[j]))))
    M=moments(p)
    small=state(p,H,M,16);big=state(p,H,M,24)
    err+=np.abs(small-big).max()
    total+=big
assert err<1e-10
if '--csv' in sys.argv:
    with Path(__file__).with_name('prime_rows.csv').open('w',encoding='utf-8',newline='') as fp:
        a=csv.writer(fp);a.writerow(['p','list',*labels]);a.writerows(audit)
print('sum of local max differences 16 vs 24:',err)
print('list','full',*labels)
for n,row in zip(names+['fprime'],total):
    print(n,*['%.12g'%s for s in row])
print('PASS; exact rows exclude L^2. Integrated columns include L^2/(S_2 X) and d beta.')
