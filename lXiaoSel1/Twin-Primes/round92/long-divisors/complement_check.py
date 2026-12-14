"""LD19: exact finite checks. Run py -3 -B complement_check.py."""
from math import gcd,lcm
from fractions import Fraction as F

def table(n):
    div = [[] for _ in range(n+1)]
    wt = [0]*(n+1)
    mu = [0]*(n+1)
    mu[1] = 1
    for d in range(1,n+1):
        div[d].append(d)
        if d > 1:
            p = div[d][1]
            # completely additive integer "logs", including repeated primes
            wt[d] = wt[d//p] + p.bit_length()
        for t in range(d+d,n+1,d):
            mu[t] -= mu[d]
            div[t].append(d)
    return mu,wt,div

def run():
    n = 1600
    mu,wt,ds = table(n+4)
    eq = crt = zeros = sq = 0
    for t in range(4,n+1):
        a = wt[t]
        lam = sum(mu[d]*(a-wt[d]) for d in ds[t])
        for cut in range(a+1):
            pos = sum(mu[d]*max(cut-wt[d],0) for d in ds[t])
            neg = sum(mu[t//q]*max(a-cut-wt[q],0) for q in ds[t])
            assert pos == lam + neg
            eq += 1
            sq += not mu[t]
        for q in ds[t]:
            d = t//q
            for e in range(1,55):
                if not mu[e]:
                    continue
                for g in (-2,2):
                    lhs = mu[d]*int((t+g)%e == 0)
                    if e%2:
                        rhs = mu[d]*int((d*q+g)%e == 0 and gcd(d*q,e)==1)
                    elif not q%2:
                        rhs = mu[d]*int((d*(q//2)+g//2)%(e//2)==0 and gcd(d*(q//2),e//2)==1)
                    else:
                        v = d//2
                        rhs = -mu[v]*int(not d%2 and (v*q+g//2)%(e//2)==0 and gcd(v*q,e)==1)
                    assert lhs == rhs
                    crt += 1
    # finite principal density, with denominator-weighted rational identity
    for e in range(1,55):
        if not mu[e]:
            continue
        for y in range(1,11):
            # wt[d] >= log2 d, so 2^10 never requires an unlisted d
            def N(b):
                return sum(F(mu[d]*max(b-wt[d],0),d) for d in range(1,2**y+1) if gcd(e,d)==1)
            lhs = sum(F(mu[d]*max(y-wt[d],0),lcm(d,e)) for d in range(1,2**y+1) if 2%gcd(e,d)==0)
            rhs = (N(y)-(0 if e%2 else N(y-wt[2])))/e
            assert lhs == rhs
            zeros += 1
    print('complements / including repeated',eq,sq,'unit congruences',crt,'principal',zeros)
    p,s = F(11,20), F(1,2)
    z = (1-p)*(1-s)
    assert 10*p+5*s == 8 and 243*p+146*s < 207
    assert (1-p)*(243*p-61)/146 < z == F(9,40)
    assert F(13,5)-4*p == F(2,5) and (304-486*p)>0
    print('corners',p,s,z,'other bound',(1-p)*(243*p-61)/146)

if __name__=="__main__":
    run()
