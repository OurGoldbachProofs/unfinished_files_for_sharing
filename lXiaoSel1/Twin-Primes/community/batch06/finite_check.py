"""Finite regression, not proof of the universal assertions. Standard library."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def fit(v,A,B,C,H):
    def go(i,a,b,c):
        if i==len(v):return True
        t=v[i]
        return ((t<=a and go(i+1,a-t,b,c))
                or (t<=b+H and t<=b+c+H and go(i+1,a,b-t,c))
                or (t<=c+H and t<=b+c+H and go(i+1,a,b,c-t)))
    return go(0,A,B,C)
def lists(D,r,prefix=()):
    yield prefix
    rem=D-sum(prefix)
    k=len(prefix)+1
    cap=rem//(3 if k%2==0 else 2)
    for i in range(1,min(r,cap)+1):yield from lists(D,i,prefix+(i,))
def interval(D,r,A,B,C,H):
    # Specify each triple by s and min(s,(D-s)/3).
    for lo,hi,tail in [(0,min(r,F(D,4)),(1,0)),(F(D,4),r,(F(-1,3),F(D,3)))]:
        if hi<lo:continue
        seg=[]
        for i,j,k in product(range(3),repeat=3):
            a,b=lo,hi
            for W,M in [({0},A),({1},B+H),({2},C+H),({1,2},B+C+H)]:
                u=(i in W)+((j in W)+(k in W))*tail[0]
                z=((j in W)+(k in W))*tail[1]
                if u>0:b=min(b,F(M-z)/u)
                elif u<0:a=max(a,F(M-z)/u)
                elif z>M:b=-1
            if b>=a:seg.append((a,b))
        last=lo
        for a,b in sorted(seg):
            if a>last:break
            last=max(last,b)
        if last<hi:return False
    return True
def test_fr():
    configs=trials=tight=0
    for D in range(4,13):
        for r in range(1,D//2+1):
            pack=list(lists(D,r))
            for H in range((D+5)//6,D+1):
                for A in range(D-H+1):
                    for B in range((D-H-A)//2+1):
                        C=D-A-B-H
                        arg=(A,B,C,H)
                        configs+=1;trials+=len(pack)
                        all_true=all(fit(v,*arg) for v in pack)
                        tri=all(fit(v,*arg) for v in pack if len(v)<=3)
                        assert all_true==tri
                        if 4*H>=D:
                            assert all_true==(r<=max(A,B+H,C+H))
                        # With real item sizes fit may fail between integer tests.
                        if (D+r+A+B)%11==0:
                            real=interval(D,r,*arg)
                            assert not real or all_true
                            tight+=1
    for k in range(1,101):
        D=8*k+8
        for e in range(1,5):
            arg=(4*4-e,e*2,8*k*4+3*e,16-4*e)
            assert sum(arg)==4*D
            assert max(arg[0],arg[1]+arg[3])<16
            assert 16*(2*k-1)<=arg[2]+arg[3]<16*(2*k+1)
    print('FR configurations, list family sizes, real interval tests, sharp data',configs,trials,tight,400)

def test_mx():
    count=checks=0
    for p in range(2,54):
        if any(p%d==0 for d in range(2,p)):continue
        neigh={h:[b for b in range(1,p) if (h*b+2)*(b*(h+2)-2)%p] for h in range(p) if h*(h+2)%p}
        cols={b:[h for h in neigh if b in neigh[h]] for b in range(1,p)}
        if p<=3:
            assert sum(map(len,neigh.values()))==1
            continue
        def test(f,e):
            nonlocal checks
            t={b:F(sum(f.get(h,0) for h in hs),len(hs)) for b,hs in cols.items()}
            for h,bs in neigh.items():
                assert sum(t[b] for b in bs)==f.get(h,0)*e*len(bs)
            checks+=1
        pairs=[(h,p-2-h) for h in range(1,(p-1)//2)]
        for a,b in pairs:test({a:1,b:-1},0)
        for a,b in pairs[1:]:
            u,v=pairs[0]
            test({a:1,b:1,u:-1,v:-1},F(4,(p-3)*(p-4)))
        f={h:(p-3)**2 if h==p-1 else 2-p for h in neigh}
        test(f,F(p*p-4*p+6,(p-2)**2*(p-3)*(p-4)))
        count+=1
    # Direct CRT check on the extremizing indicator and its conditional mean.
    n=0
    for m in (5,10,15,25,35,45,55,70,85,100,175,385):
        a=[(h,b) for h in range(m) for b in range(m) if gcd(b*h*(h+2)*(h*b+2)*(b*(h+2)-2),m)==1]
        mean=F(sum(h%5==4 for h,b in a),len(a))
        counts={};totals={}
        for h,b in a:
            counts[b]=counts.get(b,0)+1
            totals[b]=totals.get(b,0)+(h%5==4)
        assert sum(c*(F(totals[t],c)-mean)**2 for t,c in counts.items())==F(11,18)*len(a)*mean*(1-mean)
        n+=len(a)
    print('MX primes, eigenvectors, CRT pairs',count,checks,n)
if __name__=='__main__':
    test_fr()
    test_mx()