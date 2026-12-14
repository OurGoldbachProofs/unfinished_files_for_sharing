"""Finite algebra checks for dispersion.md. No claim of checking dispersion asymptotics."""
from math import gcd, prod
from itertools import product
from fractions import Fraction as F
from collections import Counter

def factor(n):
    d, out = 2, []
    while d*d <= n:
        while not n % d:
            out.append(d)
            n //= d
        d += 1
    return out + ([n] if n > 1 else [])

def phi(n):
    z = n
    for p in set(factor(n)):
        z = (z//p)*(p-1)
    return z

def modular():
    pairs = noncoprime = tests = 0
    for r in range(1,48,2):
        for q in range(1,180,2):
            a, d = q, 1
            while (g:=gcd(a,r)) > 1:
                a, d = a//g, d*g
            s = r*d
            assert s*a == r*q and gcd(s,a)==1 and phi(a)*phi(s)==phi(r*q)
            pairs += 1
            noncoprime += d>1
            for h in (-2,2):
                inv=pow(h*s,-1,a)
                for m in (h+r*q, h+q, h+r, h+s, h+a, 13, 31):
                    assert ((m-h)%(r*q)==0) == ((m-h)%s==0 and (m*inv*s-1)%a==0)
                    tests+=1
    print("CRT", pairs, noncoprime, tests)

def local():
    ps=(3,5,7,11,13)
    sqfs=[prod(p for i,p in enumerate(ps) if b>>i&1) for b in range(1<<len(ps))]
    count=0
    for f in sqfs:
        for a in (1,3**2,5*7,3*5**2*17,7*11**2*19):
            lhs=F(0)
            for j in sqfs:
                sign=(-1)**len(factor(j))
                lhs+=sign*F(phi(a*f),phi(a*f*j))
            assert lhs == prod(1-F(phi(a*f),phi(a*f*p)) for p in ps)
            count+=1
        ratio=sum(F(gcd(j,f),j*f*phi(j)) for j in sqfs)/sum(F(1,j*phi(j)) for j in sqfs)
        assert ratio == prod(F(p,p*p-p+1) for p in factor(f))
    print("Euler",count,len(sqfs))

def upper(x,blocks,m=1):
    from math import comb
    u,v=[],[]
    for i,block in enumerate(blocks):
        k=sum(x%p==0 for p in block)
        b=2*(m+i)
        u.append(sum((-1)**j*comb(k,j) for j in range(b+1)))
        v.append(comb(k,b+1))
    return prod(u),sum(w*prod(u[:i]+u[i+1:]) for i,w in enumerate(v))

def nested():
    ps=((3,5,7,11,13),(17,19,23,29,31,37))
    n=0
    for u,v in product(range(6),range(7)):
        q=prod(ps[0][:u])*prod(ps[1][:v])
        a=int(q==1)
        tiers=[upper(q,ps,m) for m in (1,2,3)]
        assert all(y-z<=a<=y for y,z in tiers)
        for F1,F2,F3 in product((0,1,6,36,150),repeat=3):
            if not F1<=F2<=F3: continue
            for prime in (0,1):
                if prime>F1: continue
                U,V=zip(*tiers)
                lhs=(U[2]-V[2])*F3-U[1]*(F3-F2)-U[0]*(F2-F1)
                assert lhs-(F1-prime)*a<=a*prime
                zcost=(U[0]-U[2]+V[2])*F3-(U[0]-U[1])*(F3-F2)
                assert prime*U[0]-zcost<=prime*a
                n+=1
    print("nested",n)

def expansion():
    # m is a real product of four, five or six distinct primes in a small toy dyad.
    X=120000
    def G(m):
        z=factor(m)
        return {4:6,5:36,6:150}.get(len(z),0) if z and z[0]>=5 and len(z)==len(set(z)) else 0
    es,fs=(3,5,7),(3,5,7,11,13)
    def coefs(ps):
        for b in product((0,1),repeat=len(ps)):
            if sum(b)<=2:
                yield prod(p for p,z in zip(ps,b) if z),(-1)**sum(b)
    for h in (-2,2):
        values={n:G(n+h) for n in range(X+1,2*X+1,2)}
        costs=Counter()
        mass=sum(values.values())
        for D,s in product((1,11,13),(1,3,5,9,15)):
            J=range(15,94,2)
            for l in J:
                for n in range(s*D*l*((X//(s*D*l))|1),2*X+1,2*s*D*l):
                    if n<=X or not values[n]: continue
                    k=n//(s*D*l)
                    costs["rough"]+=values[n]*int(all(k%p for p in es) and all(l%p for p in fs))
                    costs["major"]+=values[n]*upper(k,(es,))[0]*upper(l,(fs,))[0]
            model=F(0)
            for e,a in coefs(es):
                for f,b in coefs(fs):
                    r=s*D*e*f
                    for q in range(1,94//f+1,2):
                        if q*f not in J: continue
                        costs["expanded"]+=a*b*sum(values[n] for n in range(r*q*((X//(r*q))|1),2*X+1,2*r*q) if n>X)
                        model+=F(a*b,phi(r*q))
            rhs=F(0)
            for l in J:
                z=s*D*l
                pr=[F(phi(z),phi(z*p)) for p in es]
                # Degree 2 Bonferroni omits -p1*p2*p3.
                rhs+=F(upper(l,(fs,))[0],phi(z))*(prod(1-p for p in pr)+prod(pr))
            assert model==rhs
        assert 0<costs["rough"]<=costs["major"]==costs["expanded"]
        print(h,"mass",mass,dict(costs))

def exponents():
    k=F(1,100000)
    rho=k/100
    a=rho/100
    assert 4*a+10*rho<k and F(1,2)-a/2-a-2*a-10*rho>F(48,100)
    assert F(44,100)*(F(2,3)-F(1,100))>F(251,1000) and 24*k<F(164,1000)
    for j in range(1000):
        c=a/(32*(j+1))
        w=(64+2*j)*c
        for b,w0 in product((F(0),a),(w,rho,3*rho/2)):
            x=b+w0
            z=(1-b)/2+(j+10)*c-w0
            assert x+2*z<=1-44*c and 12*x+7*z<F(388,100) and 20*x+19*z<F(997,100)
    print("Maynard corners",6000)
if __name__=="__main__":
    modular(); local(); nested(); expansion(); exponents()
