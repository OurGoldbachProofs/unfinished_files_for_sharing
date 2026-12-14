"""Finite exact checks for B57. No prime-distribution or zero tables used."""
from fractions import Fraction as Q
from functools import cache

def divpoly(p,q):
    p=list(p)
    a=[0]*max(1,len(p)-len(q)+1)
    for j in range(len(p)-len(q),-1,-1):
        a[j]=p[j+len(q)-1]
        for i,x in enumerate(q):
            p[i+j]-=a[j]*x
    return a,p

@cache
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for j in range(1,n):
        if n%j==0:
            p,r=divpoly(p,cyclo(j))
            assert not any(r)
    return p

def identity(prime):
    n=prime-1
    g=next(g for g in range(2,prime) if len({pow(g,i,prime) for i in range(n)})==n)
    log={pow(g,i,prime):i for i in range(n)}
    count=0
    for a in range(1,n):
        for b in range(1,prime):
            for t in range(1,prime):
                poly=[0]*n
                for x in range(1,prime):
                    y=(x+b)%prime
                    if not y:
                        continue
                    for s in range(n):
                        # s=0 and s=-a are the two removed Mellin modes.
                        # Adding them back to both sides gives this complete check.
                        i=(-a*log[x]+s*(log[t]-log[y]))%n
                        poly[i]+=1
                z=(t-b)%prime
                if z:
                    poly[-a*log[z]%n]-=n
                assert not any(divpoly(poly,cyclo(n))[1])
                count+=1
    return count

def exponents():
    b=Q('.0262')
    nu=Q('.541998')
    t0,t1=Q('.014'),Q('.050')
    delta=Q('.04')
    A0,A1=(Q(20,9)*(2*b+Q(6,5)*t) for t in (t0,t1))
    bad=A0*delta
    low=(nu-A0)*delta
    proper_powers=nu/2-b
    good=min(t0,low,t1-b,proper_powers,(nu-A1)/2)
    k=Q('.473903')
    m=Q('.473900')
    P=Q('.1598')
    Q0=m+b
    c_good=tuple(1+b/2-good+e for e in (k+b+Q('.5'),1-P/2,1-Q0))
    c_bad=tuple(1+b/2+bad+e for e in (k+Q('.5'),1-P/2,1-m))
    assert A1<nu and good==t0
    assert max(c_good)==Q('1.999203') and max(c_bad)<Q('1.99315412')
    assert P<Q(101,630) and k+b<Q(53,105)
    assert (207-468*P)/389<Q('.340')
    assert Q0/(1-P)>Q('.595')
    return bad,low,t1-b,max(c_good),max(c_bad)

if __name__=='__main__':
    print('CRT full-character cases:',*[identity(p) for p in (5,7,11,13,17)])
    print('bad count, low zero, truncation, good max, bad max:',
          *(f'{float(x):.12f}' for x in exponents()))
