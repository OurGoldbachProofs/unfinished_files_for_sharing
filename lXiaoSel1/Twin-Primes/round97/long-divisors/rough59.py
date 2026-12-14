"""Exact toy tests for LD59. No simulated asymptotic estimate."""
from fractions import Fraction as F
from collections import Counter
from math import prod,gcd,lcm
from gap58 import omega,primes,log_bounds,divs

def check_const():
    # H_n-log n decreases to gamma, at n=2000 gives a rational upper bound.
    n=2000
    gamma_hi=sum(F(1,i) for i in range(1,n+1))-10*log_bounds(F(2))[0]-log_bounds(F(n,1024))[0]
    assert 0<gamma_hi<F(578,1000)
    term=total=F(1)
    for i in range(1,15):
        term*=F(578,1000)/i
        total+=term
    # next / last < .04
    assert total+term/20<F(1783,1000)
    E=sum(F(1,i) for i in range(1,10001))-13*log_bounds(F(2))[0]-log_bounds(F(10000,8192))[0]
    assert E<F(5773,10000)
    term=total=F(1)
    for i in range(1,15):
        term*=F(5773,10000)/i
        total+=term
    assert total+term/20<F(1782,1000)
    coeff=40*F(1782,1000)*log_bounds(F(2))[1]*omega()[1]*(44+96*log_bounds(F(3,2))[1])
    assert coeff<2301
    print("Dstar upper *10^9",int(coeff*10**9)+1)

def model(T,R):
    P=primes(T)
    primeset=[p for p in range(3,T+1,2) if P[p]]
    hh=lambda p:F(p,(p-1)**2)
    D={1:(F(1),F(1),1)}
    for p in primeset:
        for d,(h,r,m) in list(D.items()):
            D[d*p]=(h*hh(p),r*hh(p)/(1+hh(p)),-m)
    scales=[d for d in D if d<=R]
    J=sum(D[d][0] for d in scales)
    W={r:sum(D[d][0]*D[d//r][2]*D[d][2] for d in scales if d%r==0)/J/D[r][1] for r in scales}
    assert W[1]==1 and all(abs(x)<=len(divs(r)) for r,x in W.items())
    val=lambda k:sum(x for r,x in W.items() if k%r==0)**2
    assert sum(h*val(d) for d,(h,r,m) in D.items())*J==prod(1+hh(p) for p in primeset)
    assert sum(x*y*D[lcm(r,s)][1] for r,x in W.items() for s,y in W.items())*J==1
    return W,len(D)

def checks():
    cases=0
    for T in range(9,29):
        for R in range(3,T):
            W,count=model(T,R)
            cases+=count
    print("odd square models (support rows)",cases)
    T,B=120,83
    ss=range(1,24,2)
    alpha={s:F((s*s+s+37)%9,3) for s in ss}
    Ws={}
    C=Counter()
    for s in ss:
        R=1
        while s*(R+1)**2<=B:R+=1
        W,_=model(max(15,R),R)
        Ws[s]=W
        for r,x in W.items():
            for t,y in W.items():
                j=s*lcm(r,t)
                assert j<=B
                C[j]+=alpha[s]*x*y
    P=primes(5000)
    overlapping=samples=0
    for d in range(1,5000,2):
        val=sum(C[j] for j in C if d%j==0)
        direct=sum(alpha[s]*sum(w for r,w in Ws[s].items() if d%(r*s)==0)**2 for s in ss if d%s==0)
        assert direct==val>=0
        if any(d%(r*s)==0 and gcd(r,s)>1 for s in ss for r in Ws[s]):overlapping+=1
        A=d
        for p in divs(d):
            if P[p] and p>T:
                while A%p==0:A//=p
        if A<T:
            assert val>=alpha.get(A,0)
            samples+=1
    print("divisor identity 2500, overlapping, small",overlapping,samples)
    count=0
    for d in range(2,91):
        for e in range(1,d):
            for a in range(0,180-d,3):
                assert F(180+e-a,180-e-a)<=F(d+e,d-e)
                count+=1
    print("log ratio",count)

def actual():
    X=2**17
    P=primes(2*X+10)
    for h in [-2,2]:
        direct=Counter()
        for q in range(363,722,2):
            if P[q]:
                val=sum(P[t*q+h] for t in range((X-h)//q+1,(2*X-h)//q+1))
                assert val>0
                direct[q]=val
        chk=Counter()
        for p in range(X+1,2*X+1):
            if P[p]:
                for q in divs(p-h):
                    if 363<=q<=721 and P[q]:
                        chk[q]+=1
        assert direct==chk
        print("true shift (rows, q prime, q*t+h prime)",h,len(direct),sum(direct.values()))

if __name__=="__main__":
    check_const()
    checks()
    actual()