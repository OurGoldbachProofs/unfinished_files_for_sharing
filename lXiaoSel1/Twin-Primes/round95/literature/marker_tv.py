"""Exact identities and finite marked samples. No extrapolation in X or a."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import isqrt, log, prod
def plus(x): return max(x,0)
def mobius_sums(x):
    s=[(0,1)]
    for w in x: s += [(v+w,-j) for v,j in s]
    return s
def quadratic(x):
    return sum(j*plus(1-2*v)**2 for v,j in mobius_sums(x))
def linear(x,t):
    return sum(j*plus(t-v) for v,j in mobius_sums(x))
def integrated(x,A,B):
    return sum(j*(plus(A-v)**2-plus(B-v)**2)/(A-B) for v,j in mobius_sums(x))
def check():
    count=rep=0
    for k in range(1,6):
        for nums in combinations_with_replacement(range(1,7),k):
            for p in range(1,5):
                t=sum(nums)+p
                x=Q(p,t); w=[Q(v,t) for v in nums]; y=[v/(1-x) for v in w]
                A=Q(1,2)/(1-x); B=1-A
                assert quadratic([x]+w)==4*x*(1-x)*integrated(y,A,B)
                if k==2: assert quadratic([x]+w)<=4*x*(1-x)*2*linear(y,Q(1,2))
                count+=1
                for j in (1,2,3):
                    t=sum(nums)+j*p; s=Q(sum(nums),t); r=Q(p,t)
                    assert linear([r]+[s*v for v in y],Q(1,2))==s*(linear(y,Q(1,2)/s)-linear(y,(Q(1,2)-r)/s))
                    rep+=1
    print('pairing, marked prime power identities',count,rep)
def sample(X=2**19):
    N=2*X+3
    lp=list(range(N))
    for p in range(2,isqrt(N-1)+1):
        if lp[p]==p:
            for i in range(p*p,N,p):
                if lp[i]==i:lp[i]=p
    for h in [-2,2]:
        n0=marked=repeated=negative=0
        signed=abs_price=0
        for n in range(X+1,2*X+1):
            if lp[n+h]!=n+h or lp[n]==n: continue
            n0+=1
            z=n; P=[]
            while z>1:
                p=lp[z];P.append(p)
                while z%p==0:z//=p
            mark=P[0]; x=log(mark)/log(n); q=n//mark
            F=quadratic([log(p)/log(n) for p in P])
            signed+=F; abs_price+=abs(F)
            if F< -1e-10:negative+=1
            if q%mark==0:repeated+=1;continue
            y=[log(p)/log(q) for p in P[1:]]
            A=.5/(1-x);B=1-A
            assert abs(F-4*x*(1-x)*integrated(y,A,B))<2e-12
            marked+=1
        print('h composite marked repeated negative net abs',h,n0,marked,repeated,negative,round(signed,8),round(abs_price,8))
        assert marked+repeated==n0 and repeated*negative>0
if __name__=='__main__':
    check();sample()
