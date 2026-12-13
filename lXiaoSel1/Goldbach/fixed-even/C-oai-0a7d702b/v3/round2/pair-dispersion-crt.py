"""Exact checks for pair-dispersion-corrected.md. Python 3.9+, standard library."""
from fractions import Fraction as R
from itertools import permutations, product
from math import gcd

def inv(a,m):
    return pow(a,-1,m)

def positive_crt(r,m,s,n):
    # x = r mod m and x = s mod n, with common factors allowed.
    g = gcd(m,n)
    assert (s-r)%g == 0
    return r + m*(((s-r)//g)*inv(m//g,n//g)%(n//g))

def first(N,a,b,q,i,s,n,y):
    # n = n1, y = n2. These are integer aliases, with no prime tests.
    A = N*(b-a)
    assert q%a == 0 and (n-y)%q == 0
    f,c = (n-y)//q,b*n*s
    L = n*s*inv(s,b)
    z = y-L
    assert gcd(b*n,q*i)==gcd(b*y,q*s)==gcd(n,y)==gcd(i,s)==1
    m = positive_crt(A*inv(b*n,q*i)%(q*i),q*i,A*inv(b*y,q*s)%(q*s),q*s)
    assert (b*n*m-A)%(q*i)==(b*y*m-A)%(q*s)==0
    if f%b==0:
        assert z%b==0 and (n-y)%(q*b)==0
        return None
    assert gcd(z*i,c)==1
    X=A*f*inv(z*i,c)%c
    num=A+q*i*X
    assert num%(b*n)==0 and (num//(b*n)-m)%(q*i*s)==0
    # Use the common denominator q*i*s*b*n for the complete first phase.
    for k in (-3,1,4):
        assert k*(m*b*n-A-q*i*A*f*inv(z*i,c))%(q*i*s*b*n)==0
    return X,num,num//(b*n)

def old_failure():
    N,a,b,q,i,s,n,y=26,5,7,55,19,23,1,166
    A=N*(b-a)
    c=b*n*s
    X=A*((n-y)//q)*inv(y*i,c)%c
    num=A+q*i*X
    assert (X,num,num%(b*n))==(17,17817,2)
    repaired=first(N,a,b,q,i,s,n,y)
    assert repaired==(86,89922,12846)
    print("Old X, numerator, remainder:",X,num,num%(b*n))
    print("New X, numerator, representative:",repaired)
    n,y=311,421
    X=A*((n-y)//q)*inv(y*i,b*n*s)%(b*n*s)
    assert X==17671 and (A+q*i*X)%(b*n)==933
    assert first(N,a,b,q,i,s,n,y)==(24824,11916*b*n,11916)
    print("Second counterexample:",n,y,X,933,24824,11916)

def test_first():
    counts=[0]*7
    for a,b in permutations((5,7,11),2):
        for N in (2*13,2*17):
            for i,s in permutations((3,13,17,19),2):
                for j in (1,i,s,i*s):
                    q=a*j
                    if gcd(q*i*s,b*N*(b-a))>1:
                        continue
                    for n in range(1,90):
                        for f in (-b,-2,-1,1,2,b):
                            y=n-q*f
                            if y<=0 or gcd(n,y)>1 or gcd(n,q*i)>1 or gcd(y,q*s)>1:
                                continue
                            ans=first(N,a,b,q,i,s,n,y)
                            if ans is None:
                                counts[6]+=1
                                continue
                            for k,v in enumerate((True,n%b==0,y%b==0,q%(i*s)==0,
                                                  max(n,y)<2*min(n,y),f<0)):
                                counts[k]+=v
    assert min(counts)>0
    print("First [total, b|n1, b|n2, is|q, comparable, f<0, excluded b|f]:",counts)

def test_second():
    counts=[0]*5
    for a,b in permutations((5,7),2):
        for s,n,i,j in product((3,11),range(1,18),(13,17),(13,17)):
            c=b*n*s
            r=i*j
            if gcd(c,r)>1:
                continue
            L=n*s*inv(s,b)
            A=26*(b-a)
            delta=2*j+i
            d=A*(-3)*delta*inv(r,c)
            for l in (1,a):
                if gcd(c,l)>1:
                    continue
                # l=a retains the first slope progression. l=1 drops it.
                for vp in range(1,c):
                    if gcd(vp,c)>1:
                        continue
                    z=l*vp%c
                    y=positive_crt((z+L)%c,c,n%l,l)
                    for k in (-2,0,3):
                        # Multiply the phase by l*c. 1/(l*b) = n*s/(l*c).
                        residue = l*d*inv(z,c)+k*y
                        complete = l*(d*inv(l,c)*inv(vp,c)+k*vp)
                        twist = n*s*k*inv(s,l*b)
                        assert (residue-complete-twist)%(l*c)==0
                        for t,v in enumerate((l==a,l==1,n%b==0,k<0,i==j)):
                            counts[t]+=v
    assert min(counts)>0
    print("Second [fixed, grouped, b|n1, k<0, repeated prime]:",counts)

def budgets():
    # Fraction inputs in millionths. Upper bounds use independent extrema.
    th=R(7,32)
    def row(name,mode,p0,p,d0,d,t0,t,u0,u):
        rho = R(2,100)
        lo,hi=p0-d+t0,p-d0+t
        assert 0<lo<=hi<rho and p0+d0+t0>1 and p+d<1
        fixed=mode=='fixed'
        shift = u if fixed else R(0)
        levels = R(3,2)*u0 if fixed else u0
        alpha = 3*u if fixed else 2*u
        extra = R(0) if fixed else u
        diag=2*p+t-1+extra
        assert hi+2*(p+d+t-1)-p0+extra<0
        cost0=p+d+6*t-2+alpha+max(0,R(1,2)-3*t0-levels)
        cost1=2*p+2*d+4*t-3+alpha+max(0,R(1,2)-2*t0-levels)
        length=2*p+t+extra-1
        c0=cost0+th*shift+max(th*(1-p0-d0),length)
        c1=cost1+th*shift+max(0,length)
        assert max(diag,c0,c1)<0
        print(name,"Fmin, diagonal, distinct^2, repeated^2:",
              *[str(v) for v in (lo,diag,c0,c1)])
    def z(s):return R(s,10**6)
    row('fixed','fixed',*map(z,(429900,430100,500100,500300,80000,80200,149000,150000)))
    for name,m,d0,d,t0,t,u in [('narrow',10,500002,500010,166700,166710,63000),
                              ('wide',500,500050,500300,168000,168200,59000)]:
        row(name,'grouped',R(1,3)-z(m),R(1,3)+z(m),*map(z,(d0,d,t0,t,0,u)))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    old_failure()
    test_first()
    test_second()
    budgets()
