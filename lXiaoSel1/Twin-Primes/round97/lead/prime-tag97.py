"""R97z.4. Exact tests of CRT modes, denominator collisions and size margins.
No script can verify the asymptotic distribution inputs from finite data."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product, permutations
from math import gcd, lcm
from collections import Counter
H=sha256()
def save(*row):
    H.update((repr(row)+'\n').encode('ascii'))
def crt(a,q,r,s,n1,n2):
    b=a*pow(n1,-1,q)%q
    br=a*pow(n1,-1,r)%r
    bs=a*pow(n2,-1,s)%s
    x=b*pow(r*s,-1,q)*r*s+br*pow(q*s,-1,r)*q*s+bs*pow(q*r,-1,s)*q*r
    return x%(q*r*s)
def modes():
    # DFT inversion pointwise. Sum over h mod qrs, r,s not dividing h,
    # of e_(qrs)(h*(x-m)) by inclusion-exclusion; do not drop q|h.
    C=Counter()
    for a,q,(r,s) in product((-2,2),(3,9,15,25,27),permutations((5,7,11),2)):
        if gcd(q,r*s)!=1:continue
        for n1 in (1,2,4,7,8,11,13):
            if gcd(q*r,n1)>1:continue
            n2=n1+q
            if n2%s==0:continue
            x=crt(a,q,r,s,n1,n2)
            Q=q*r*s
            assert x*n1%q==a%q==x*n2%q
            assert x*n1%r==a%r and x*n2%s==a%s
            for m in range(Q):
                left=q*(m*n1%q==a%q)
                left*=r*(m*n1%r==a%r)-1
                left*=s*(m*n2%s==a%s)-1
                right=sum(sign*d for d,sign in ((Q,1),(q*s,-1),(q*r,-1),(q,1)) if (x-m)%d==0)
                assert left==right
                C['nonzero' if left else 'zero']+=1
            save(a,q,r,s,n1,n2,x)
    return C
def collide():
    C=Counter()
    for a,q in product((-2,2),(9,15,25,49)):
        rows=[(r,s,h) for r,s in permutations((5,7,11,13,17),2) for h in (-20,-15,-10,-5,-3,-2,1,6,11,19) if gcd(q*h,r*s)==1]
        for (r,s,h),(u,v,j) in product(rows,repeat=2):
            D=h*u*v-j*r*s
            if D==0:
                assert (r,s,h)==(u,v,j) or (r,s,h)==(v,u,j)
                C['diagonal']+=1;continue
            C['off']+=1
            d=lcm(r,s,u,v)
            t=a*D*pow(r*s*u*v,-1,q)%q
            assert gcd(t,q)==gcd(D,q)
            n=1
            while gcd(n,q*r*u)>1 or gcd(n+q,s*v)>1 or gcd(n+d,q)>1:n+=1
            def phase(n):
                return F(h*crt(a,q,r,s,n,n+q),q*r*s)-F(j*crt(a,q,u,v,n,n+q),q*u*v)
            e=phase(n+d)-phase(n)
            f=F(t*(pow(n+d,-1,q)-pow(n,-1,q)),q)
            assert (e-f).denominator==1
            if t==0:C['q divides D']+=1
            elif gcd(D,q)>1:C['proper gcd']+=1
            if r==v or s==u:C['swap']+=1
            save(a,q,r,s,h,u,v,j,n,e,f)
    return C
def margins():
    a=F(5,1000)
    h=F(11,10)
    # Exponents relative to R for the r=s terms; n=N/sqrt(X),
    # m=M/sqrt(X), z=QR/sqrt(X).
    diag=[]
    for m,n,z in product((-a,a),repeat=3):
        den=m+2*n+1-z
        diag.extend((z+n+max(0,n-z)+max(0,m-z)-den,
                     z-1+n+1+n-z+max(0,m-z)-den,
                     z-2+n+1+n-z+1+m-z-den))
    assert max(diag)<=F(-95,100)
    off=2*h+2*(1+2*a)+4+(h+2)/2
    assert off<F(11)
    assert (F(1,2)+F(2,1000)*a)*F(3,2)+F(2,1000)*11<1-F(2,1000)*2*a-F(19,100)
    return max(diag),off
if __name__=='__main__':
    print(modes());print(collide());print(margins());print(H.hexdigest())

