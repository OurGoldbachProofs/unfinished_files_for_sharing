"""R97q: integer and rational checks, plus finite illustrations of (6).
No external libraries. The adjacent LD52 integer ledger is used as a premise.
Run py -3 -B contract97.py, without -O.
"""
import sys
from math import log, exp, sqrt, gcd, fsum, prod
from hashlib import sha256
from fractions import Fraction as F
from pathlib import Path

ld=Path(__file__).resolve().parents[1]/'long-divisors'
f52=ld/'reclaim52.py'
assert sha256(f52.read_bytes()).hexdigest().startswith('0375b378')
sys.path.insert(0,str(ld))
from reclaim52 import floor_rough, DEN, GRID

def lg(x):
    v=(x-1)/(x+1)
    assert 0<=v<F(2,3)
    a=sum(2*v**j/j for j in range(1,161,2))
    return a, a+2*v**161/(161*(1-v*v))

def floor(z):
    return z.numerator//z.denominator

def cert(a,m):
    i=1/a
    x=lg(1/(1-a))
    y=lg((1-a)/a)
    lo=(-a+x[0])/a**2+y[0]
    hi=(-a+x[1])/a**2+y[1]
    assert 0<lo<hi<i-1
    u0=-1+hi/3+F(19,2025)*(i-1-hi)
    l0=-1+lo/3-F(1,45)*(i-1-lo)
    u=(16*m-i)/45
    upper=i/3-l0
    gap=u-u0
    print('a,m,lower M,U,D,upper D (last four, scale 10^12)',
          a,m,*[floor(t*10**12) for t in (m,u,gap)],-floor(-10**12*upper))
    if a==F(1,4):
        assert l0>F('-.461680') and u0<F('-.42064163') and upper<F('1.795014')
    return u,gap,upper

def constants():
    a=F(1,4)
    assert cert(a,F('.6001'))[1]>F('.54512163')
    assert cert(a,F('.6094'))[1]>F('.54842829')
    rows=[floor_rough(i) for i in range(2057,2501)]
    assert rows[0]==100700039774 and rows[-1]==77549638917 and GRID==10000
    assert all(x>y for x,y in zip(rows,rows[1:]))
    m=sum(F((x-y)*i**2,DEN*2500**2) for i,(x,y) in
          enumerate(zip(rows,rows[1:]+[0]),2057))
    assert m==sum(F(x*(i**2-(i-1)**2*(i!=2057)),DEN*2500**2)
                  for i,x in enumerate(rows,2057))
    u,g,_=cert(a,m)
    assert m>F('.97934785') and u>F('.25932368') and g>F('.67996531')
    assert (1+F(1,3))*F('.19449276')<u
    cert(F('.212'),F('1.00130'))

def finite(X=2**16):
    M=2*X+2
    sp=list(range(M+1))
    for p in range(2,int(sqrt(M))+1):
        if sp[p]!=p: continue
        for j in range(p*p,M+1,p):
            if sp[j]==j: sp[j]=p
    mu=[0,1]; om=bytearray(M+1)
    for n in range(2,M+1):
        p=sp[n]; j=n//p
        mu.append(-mu[j] if j%p else 0)
        om[n]=om[j]+1
    W=[F(0),F(-1)]
    for j in range(2,65):
        W.append(-W[-1]/3-4*W[-2]/45)
    assert W[2:5]==[F(1,3),F(-1,45),F(-1,45)] and max(map(abs,W[5:]))==F(19,2025)
    z=complex(-1,sqrt(11/5))/6
    assert max(abs(-((z**j).imag/z.imag)-float(t)) for j,t in enumerate(W))<1e-15
    digest=sha256()
    for cut in (13,64):
        R=[0]*(M+1); A=[0]*(M+1)
        for d in range(1,cut):
            v=mu[d]*(cut-d)
            for n in range(d,M+1,d): R[n]+=v
            for e in range(1,cut): A[d*e//gcd(d,e)]+=v*mu[e]*(cut-e)
        total=[0]*(M+1)
        for t,w in enumerate(A):
            if w:
                assert mu[t] and abs(w)<=(cut-1)**2*3**om[t]
                for n in range(t,M+1,t): total[n]+=w
        assert all(total[n]==R[n]**2 for n in range(1,M+1))
        # Independent inversion on the full observed segment.
        for d in range(1,M+1):
            if not R[d]: continue
            for i in range(1,M//d+1):
                A[d*i]-=mu[i]*R[d]**2
        assert not any(A)
        digest.update(str(total).encode('ascii'))
    print('lcm and inverse, each',2*M,digest.hexdigest())
    L=log(X); a=.212; Y=exp(sqrt(L))
    V=prod(1-1/p for p in range(2,int(Y)+1) if sp[p]==p)
    stop=int(X**a)
    ramp=[0]+[mu[d]*max(0.,1-log(d)/(a*L)) for d in range(1,stop+1)]
    A=[0.]*(stop*stop+1); R=[0.]*(M+1)
    for d in range(1,stop+1):
        for n in range(d,M+1,d): R[n]+=ramp[d]
        for e in range(1,stop+1):
            A[d*e//gcd(d,e)]+=ramp[d]*ramp[e]
    for h in (-2,2):
        def diff(n):
            u=n+h
            return float(sp[u]==u)-(1/(V*log(u)) if sp[u]>Y else 0.)
        true=counter=twins=overlap=0
        for n in range(X+1,2*X+1):
            true+=sp[n+h]==n+h
            counter+=sp[n+h]>Y
            twins+=(sp[n]==n and sp[n+h]==n+h)
        direct=fsum(float(W[om[n]])*R[n]**2*diff(n) for n in range(X+1,2*X+1))
        terms=[]
        for t,c in enumerate(A):
            if not c: continue
            for m in range(X//t+1,2*X//t+1):
                assert om[t*m]==om[t]+om[m]
                overlap+=gcd(t,m)>1
                terms.append(-((z**om[t])*(z**om[m])).imag*c*diff(t*m)/z.imag)
        via=fsum(terms)
        assert abs(direct-via)<1e-9 and overlap>0
        print('raw X,h,true,reference support,twins,t-m overlaps,direct,grouped',
              X,h,true,counter,twins,overlap,'%.11f'%direct,'%.11f'%via)
if __name__=='__main__':
    constants()
    finite()
