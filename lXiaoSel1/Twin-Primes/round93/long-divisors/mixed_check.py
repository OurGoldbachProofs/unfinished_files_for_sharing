"""LD26: combinatorial and arithmetic exact fixtures only. Run py -3 -B mixed_check.py."""
from collections import Counter
from math import log

N=22000; U=25; Z=7
mu=[1]*(N+1); smooth=[1]*(N+1)
div=[[] for _ in range(N+1)]
for d in range(1,N+1):
    for m in range(d,N+1,d): div[m].append(d)
    if d>1 and len(div[d])==2:
        for m in range(d,N+1,d):
            mu[m]*=-1
            if d<=Z:
                p=d
                while m%(p*d)==0:p*=d
                smooth[m]*=p
        for m in range(d*d,N+1,d*d):mu[m]=0

rows=Counter()
for m in range(2,N+1):
    s=smooth[m]; r=m//s
    assert sum(mu[d] for d in div[m] if smooth[d]==d)==(s==1)
    assert sum(mu[m//d] for d in div[m] if smooth[d]==d)==(s==1)*mu[m]
    assert -mu[m]==sum(mu[m//q] for q in div[m] if q>1)
    # Test the expanded first-leg truncation WITHOUT numerical cutoffs.
    bands=[(2,3),(5,7)]
    occupied=lambda x:sum(any(x%p==0 for p in pair) for pair in bands)
    lhs=Counter()
    for l in div[m]:
        if smooth[l]!=l or occupied(l)<2: continue
        for q1 in div[l]:
            for q2 in div[m//l]:
                if smooth[q2]!=1:continue
                for f in div[m//l//q2]:
                    if smooth[f]==f:
                        lhs[q1*q2]+=mu[l//q1]*mu[m//l//q2//f]
    assert all(lhs[q]==(occupied(m)>=2)*mu[m//q] for q in div[m])
    if r<=U*U: continue
    rows['tested']+=1
    got=Counter()
    for a in div[s]:
        b=s//a
        # Type I-A
        for d0 in div[r]:
            if d0<=U:
                got[b*(r//d0)]+=mu[a]*mu[d0]
                rows['Ia']+=1
        # Type I-B
        for q0 in div[r]:
            if q0<=U:
                for d1 in div[r//q0]:
                    if d1<=U:
                        for d2 in div[r//q0//d1]:
                            if q0*d2<=U:
                                assert d1*q0*d2<=U**2
                                got[b*q0]-=mu[a]*mu[d1]*mu[d2]
                                rows['Ib']+=1
                                rows['Ib nonunit q0']+=q0>1
        # Both Type II terms as coefficients of a separated k' column.
        for kp in div[r]:
            d1=r//kp
            if d1<=U or kp<=U: continue
            assert smooth[kp]==1 and smooth[s*d1]==s
            got[b*kp]+=mu[a]*mu[d1]
            rows['IIa']+=1
            for q0 in div[kp]:
                if q0<=U:
                    beta=-sum(mu[z] for z in div[kp//q0] if z*q0<=U)
                    got[b*q0]+=mu[a]*mu[d1]*beta
                    rows['IIb nonzero']+=bool(beta)
                    rows['IIb nonunit q0']+=bool(beta and q0>1)
    assert set(got).issubset(div[m])
    assert all(got[q]==mu[m//q] for q in div[m])
assert min(rows[k] for k in ('Ia','Ib','IIa','IIb nonzero'))>0
print(dict(rows))
print('limiting constant',.5/log(2))
