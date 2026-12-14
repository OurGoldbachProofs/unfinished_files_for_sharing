"""Exact finite diagnostics for B56: prime-square character lifting, auxiliary accounting.
Not an asymptotic proof; no external inputs or writes.
"""
from fractions import Fraction as Q
from math import gcd

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def log_table(p):
    m=p*p
    units=p*(p-1)
    def table(g):
        ans={}
        x=1
        for j in range(units):
            ans[x]=j
            x=x*g%m
        return ans
    return next(t for g in range(2,m) if gcd(g,m)==1 and len(t:=table(g))==units)

def lift(p):
    log=log_table(p)
    hits=0
    for initial in range(1,p*p):
        if initial%p==0:
            continue
        for step in range(1,p):
            u=[(initial+p*step*j)%(p*p) for j in range(p)]
            # On the coset only the additive slope modulo p can vary.
            a=(log[u[1]]-log[u[0]])//(p-1)%p
            assert a
            for k in range(p*(p-1)):
                assert all((k*(log[t]-log[initial])-k*a*(p-1)*j)%(p*(p-1))==0
                           for j,t in enumerate(u))
                assert (k*a%p!=0)==(k%p!=0)
                hits+=1
    return hits

def lower_aux_test():
    count=0
    # The tail test is only finite. Infinite tail in the draft is bounded analytically.
    for delta in range(1,49):
        for cutoff in (1,2,3,5,8,13,21):
            val=sum((Q(gcd(c,delta),c*c) for c in range(cutoff,257)),Q(0))
            assert val <= Q(2*len(divisors(delta)),cutoff)
            count+=1
    return count

def split_price():
    checks=0
    p,u,h=101,131,13
    K=p*u*h
    for g0 in (1,5,7,35):
        for b0_aux in (1,11,17,187):
            # q0 with no lift; lift with inactive left at h; lift active on both at h.
            for lifted,common_has_h in ((False,False),(True,False),(True,True)):
                b0=b0_aux*(h if lifted and not common_has_h else 1)
                g=g0*(h if common_has_h else 1)
                b=g*b0
                q=K*b  # lifted K fixes h once, and b already contains the lift
                fixed=g*(h if common_has_h else 1)
                assert q%fixed==0 and gcd(fixed,q//fixed)==1
                q0=q//fixed
                assert Q(fixed,K*b0)==Q(g,q0)
                # The kernel contributes 1/sqrt(g), and exception count sqrt(g).
                # So after summing fixed characters, q0*g <= q, with equality in
                # the first two branches. The lift's extra h is never an expense.
                assert q0*g<=q
                checks+=1
    return checks

def partial_shift():
    tests=0
    for p in (5,7,11,13,17,19,23,29,31):
        for e in range(1,p):
            allowed=[y for y in range(1,p) if y!=e]
            f=[0]*p
            y,z=allowed[:2]
            f[y],f[z]=1,-1
            out=[0]+[f[(x+e)%p] for x in range(1,p)]
            assert sum(out)==sum(f)==0
            assert sum(x*x for x in out)==sum(x*x for x in f)==2
            tests+=1
    return tests

def exponents():
    k=Q(473903,10**6)
    D=Q(26,1000)
    proper=Q(458002,10**6)
    assert k+D<Q(1,2)
    assert proper+Q(3,2)*D<Q(1,2)
    assert D<Q(541998,6*10**6)
    assert Q(473900,10**6)+Q(262,10**4)>Q(1,2)
    return Q(3,2)+k+D,Q(3,2)+proper+Q(3,2)*D,Q(3,2)+k+Q(262,10**4)

if __name__=='__main__':
    print('lift phases:',[lift(p) for p in (5,7,11,13)])
    print('CRT split / tail / equal-norm partial shifts:',split_price(),lower_aux_test(),partial_shift())
    print('exponents:',*(f'{float(e):.6f}' for e in exponents()))
