"""R86 LD-P — exact exponents, sharp toy CRT and formal-log identities."""
from fractions import Fraction as F
from math import gcd
from collections import Counter,defaultdict

B=((F(1,12),F(1,3)),(F(25,286),F(79,286)),(F(3,28),F(79,700)),(F(1),F(-1,2)))
def E(p,s):
    v=tuple((1-b)*(p+s-1)+(p-s)/2-a*p for a,b in B)
    assert v==((13*p+2*s-8)/12,(325*p+64*s-207)/286,
                (896*p+271*s-621)/700,p+s-F(3,2))
    return v
def powers():
    w=F(21,40)
    assert max(E(w,w))==-F(111,11440)
    assert 2*w-1-w/12==F(1,160)
    print(".525 exponents",*E(w,w),"singleton loss",F(1,160))
    print("mixed maxima",*E(F(532,1000),F(1,2)))
    assert max(E(F(207,389),F(207,389)))==0
    assert max(E(F(7,13),F(1,2)))==0
    for a,b in B:assert min(1-b+F(1,2)-a,1-b-F(1,2))>0
    assert 389*532<=206990 and 325*526+64*500<=206990
    assert 325*515+64*515<=206990
    assert (2*523-47,7*523+5*60,19*523+60)==(999,3961,9997)
    print("one cut: diagonal",F(207,389),"hyperbolic excess",F(1,26))
def mu(n):
    p,h=2,1
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0:return 0
            h=-h
        p+=1
    return h if n==1 else -h
def crt():
    X=2**16
    ds={d:mu(d) for d in range(3,4096,2) if X**21<d**40<=2**40*X**21}
    assert len(ds)>100 and min(ds)**200>X**103
    bins=defaultdict(list)
    for d in ds:
        for m in range((X-2)//d+1,(2*X+2)//d+1):
            if m%2:bins[d*m].append((d,m))
    for h in (2,-2):
        raw=Counter();exact=Counter()
        for n in range(X+1,2*X+1,2):
            for d,m in bins.get(n,()):
                for e,r in bins.get(n+h,()):
                    assert gcd(d,e)==1 and gcd(m,r)==1
                    raw[m,r]+=ds[d]*ds[e]
        for d in ds:
            for e in ds:
                if gcd(d,e)!=1:continue
                u=(e-h*pow(d,-1,e))%(2*e)
                assert u%2 and (d*u+h)%e==0
                q=(X-d*u)//(2*d*e)+1
                m=u+2*e*q
                if X<d*m<=2*X:
                    r=(d*m+h)//e
                    assert d*m+2*e*d>2*X and r%2
                    exact[m,r]+=ds[d]*ds[e]
        assert raw==exact and sum(abs(z) for z in raw.values())>0
        print("X,h,box,#nonzero log-pairs,signed #",X,h,(min(ds),max(ds)),
              sum(z!=0 for z in raw.values()),sum(raw.values()))
if __name__=="__main__":
    powers()
    crt()
