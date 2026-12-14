"""R97r-Q: rational constants, correction policy, CRT and finite row tests.
No floating certificates or statistical assumptions; no large-X claim from replay.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, gcd, comb
from random import Random

def logpair(n,m):
    x=F(n-m,n+m)
    assert 0<=x<F(1,3)
    z=2*sum(x**(2*j+1)/(2*j+1) for j in range(30))
    return z,z+2*x**61/(61*(1-x*x))

def constants():
    a,A=logpair(78,57)
    b,B=logpair(43,22)
    u=1+(78*a-22*B)/17
    U=1+(78*A-22*b)/17
    C=F('0.69491140')   # first97.py
    assert F('1.57187182')<u<U<F('1.57187183')
    tv=(1-C)*(U-1)/(U-C)
    chi=(1-C)*(U-1)
    vt=F('.20128')
    assert tv<F('.19896') and chi<F('.17448')
    assert U*(1-vt)**2<C*(1+vt)**2
    assert (U-C)**2<4*U*C*F('.17602')
    return int(10**15*u),int(10**15*U)+1,int(10**12*tv)+1,int(10**12*chi)+1

def allparts(m,r,p):
    if r==1:
        if m>=p:yield (m,)
    else:
        for x in range(p,m//r+1):
            for t in allparts(m-x,r-1,x):yield (x,)+t

def shapes():
    # Formal labelled masses: distinct true primes may be in the same bin.
    n=200
    def d(x):return x-44 if 44<x<=86 else 0  # scaled by 34
    cases=[0]*7; groups=[0]*3
    for l in range(1,7):
        for w in allparts(n,l,33):
            sums=[(sum(w[i] for i in I),(-1)**r,sum(d(w[i]) for i in I))
                for r in range(l+1) for I in combinations(range(l),r)]
            if any(s==100 for s,a,b in sums):continue
            raw=sum(a for s,a,b in sums if s<100)
            inc=-sum(a*b for s,a,b in sums if s<100)
            R=l==3 and w[0]>44 and w[0]+w[1]>114
            rho=raw
            if l==5:rho=0
            if l==3 and w[2]<100 and not R:rho+=2
            assert rho==(l==1)-2*R
            if l==3 and w[2]>100 or l==4 and w[3]>100:assert inc==0
            sig=34*rho+(0 if l in (4,5) or l==3 and not R else inc)
            assert sig==34*(l==1)+(d(w[0]) if l==2 else 0)
            if l==4 and w[3]<100:
                x,y,z,v=w
                if x+y+z<=122:s,t,j=x,y+z,0
                elif x+v>100:s,t,j=x,v,1
                else:s,t,j=y,z,2
                assert s+t>100
                if j<2:assert s+t<=122 and 4*s+t<=250 and t<=89
                else:assert 7*(s+t)<800 and s<=t and 4*t<=3*(s+t)
                groups[j]+=1
            cases[l]+=1
    assert min(groups)>0
    return cases[1:],groups

def crt():
    count=ok=0
    for h,t,r,D,E,f in product((-2,2),(5,7),(1,11),(1,3,15),(1,3,5,7,11,13,15),(1,13)):
        mod=2*D*E*f
        units=sum(not (j%(D*f)) and not ((t*r*j+h)%E) for j in range(1,mod,2))
        assert units==int(gcd(E,t*r*D*f)==1)
        bases=(t*r*D*f) % E
        if units:
            assert gcd(E,bases)==1
        count+=1;ok+=units
    # Relative local weights after removing small primes in the 4-column proof
    for p in (5,7,11,13,17):
        q=F(1,p)
        assert 1-2*q==(1-q)**2*(1-1/F(p-1)**2)
    assert F(1,2)*9*(1-F(2,3))==2*(1-F(1,4))
    return count,ok

def tables():
    # Uniform exact-identity tests at every subset; the independent comparison
    # tables are rational here.  Use a dominating positive table for signs.
    rng=Random(91277);n=7;N=1<<n
    marks=(3,5,7,11,13,17,19)
    pi=[prod(F(1,p-1) if s>>j&1 else F(p-2,p-1) for j,p in enumerate(marks)) for s in range(N)]
    assert sum(pi)==1
    C=F('.6949114');U=F('1.57187183')
    seen=0
    for i in range(9):
        z=[rng.randint(-1,2) for s in range(N)]
        def inc(w):return [sum(w[t] for t in range(N) if t&s==s) for s in range(N)]
        a=inc(z);b=inc(list(map(abs,z)))
        for J in range(1,9):
            acc=0
            for s in range(N):
                est=sum((-1)**((s^t).bit_count())*a[t] for t in range(N)
                        if s&t==s and t.bit_count()<J)
                acc+=abs(est-z[s]);seen+=1
            assert acc<=(2**J+1)*sum(b[t] for t in range(N) if t.bit_count()==J)
        x=[C if v<0 else U for v in z]
        m=sum(p*v for p,v in zip(pi,x))
        tv=sum(p*abs(v/m-1) for p,v in zip(pi,x))/2
        chi=sum(p*(v/m-1)**2 for p,v in zip(pi,x))
        assert tv==(U-m)*(m-C)/(m*(U-C))
        assert chi==(U-m)*(m-C)/m**2
    return seen

if __name__=='__main__':
    assert __debug__
    print('U down/up (1e15), TV, chi2 up (1e12):',constants())
    print('shapes 1..6, 4-way branches:',shapes())
    print('CRT all, compatible:',crt())
    print('label inversions:',tables())
