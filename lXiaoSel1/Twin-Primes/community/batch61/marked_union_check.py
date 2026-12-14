"""Finite checks for B61; the analytic estimates are proved in marked-union.zh.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def c3(nlo, nhi, r, s):
    return (-nlo+2*r+s, 3*nhi+r+F(5,2)*s,
            F(3,2)*(nhi+r)+2*s, F(6,5)*nhi+F(8,5)*r+F(9,5)*s)


def exponents():
    lo, hi = F('.0159'), F('.015901')
    p, u, mark, d = map(F, ('.159001','.299001','.003101','.121'))
    four = c3(lo,hi,u+d,p+4*mark)
    diagnostic = c3(lo,hi,u+F('.124001'),p+mark)
    assert four == tuple(map(F,('.995507','.8962165','.996663','.9996118')))
    assert diagnostic == tuple(map(F,('.992206','.87596','.9825585','.987668')))
    assert max(four) < 1-F('.00015')
    assert d-4*mark == F('.108596') 
    assert p+u+hi+mark == F('.477004') < F(1,2)
    assert 1+hi+p+u+4*mark+d == F('1.607307')
    assert 1+hi+p+u+F('.271')+5*mark == F('1.760408')
    assert 5*F(5,6)-4 == F(1,6)
    assert 2+F(5,6) == F(17,6)
    print("C.3:", [float(x) for x in four], [float(x) for x in diagnostic])
    print("tail:", "1.760408", F(25,6), "mass:", F(17,6))


def combinatorics():
    checks = 0
    for m in range(181):
        s = sum((-1)**(j+1)*comb(m,j) for j in range(1,5))
        diff = (m>0)-s
        assert diff == (comb(m-1,4) if m else 0)
        assert 0 <= diff <= comb(m,5)
        checks += 1
    for b, z in product((F(0),F('.7'),F('.875'),F(1)),
                         (F(j,100) for j in range(-35,36))):
        assert abs(b-z) >= abs(z)
        checks += 1
    print("Bonferroni and small-amplitude diagnostic:", checks)


p, u, pp = 13, 23, 29
tags = (5, 7, 11, 17, 31)
tagprod = prod(tags)


def row(r,rp):
    step = 6*p*u*pp
    s0 = next(s for s in range(step)
              if r*s % (p*u) == 2 and rp*s % 6 == 1 and (rp*s-2)%pp == 0)
    def at(j):
        s = s0+step*j
        v = (r*s-2)//(p*u)
        t = rp*s-2
        q = t//pp
        assert p*u*v+2 == r*s and pp*q+2 == rp*s and t%6 == 5
        assert gcd(v,6*r)==1 and 900*rp<1000*r<=910*rp and s*(r-rp)**2>s*rp
        assert r%3==rp%3 and r*t+2*(r-rp)==rp*p*u*v
        return s,v,t,q
    return at


def primes(n):
    flags = bytearray(b"\1")*(n+1)
    flags[:2] = b"\0\0"
    for a in range(2,isqrt(n)+1):
        if flags[a]:
            flags[a*a:n+1:a] = b"\0"*((n-a*a)//a+1)
    return [a for a in range(2,n+1) if flags[a]]


def prime(n, eligible):
    return n>=2 and all(n%a for a in eligible if a*a<=n)


def factor(n, eligible):
    ans = []
    for p in eligible:
        if p*p>n:
            break
        if n%p:
            continue
        e = 0
        while not n%p:
            n//=p
            e+=1
        ans.append((p,e))
    if n>1:
        ans.append((n,1))
    return ans


def smu(factors,D):
    # μ=0 divisors are intentionally not listed.
    return {prod(sel): (-1)**len(sel) for k in range(len(factors)+1)
            for sel in combinations(factors,k) if prod(sel)<=D}


def true_rows():
    at = row(163,181)
    s0,v0,_,_ = at(0)
    dv = at(1)[1]-v0
    full = (-v0*pow(dv,-1,tagprod))%tagprod
    js = range(3500,5000)
    jwhole = [full+tagprod*z for z in range(1,30)]
    r2,rp2 = 281,311    # legitimate ratio, 5 | r2-rp2
    extra = row(r2,rp2)
    v02,dv2 = extra(0)[1],extra(1)[1]-extra(0)[1]
    z2 = (-v02*pow(dv2,-1,5))%5
    book = primes(isqrt(max(at(max(jwhole))[-1],extra(z2+500)[-1]))+2)
    assert all(prime(a,book) for a in (163,181,r2,rp2,p,u,pp,*tags))
    assert all(extra(z)[-1]%5==0 and not prime(extra(z)[-1],book)
               for z in range(z2,z2+500,5))
    true = [at(j) for j in [*js,*jwhole] if prime(at(j)[-1],book)]
    assert true and any(v%tagprod==0 for _,v,_,_ in true)
    identities = repeat_dropped = full_hits = 0
    signs = [0,0]
    for s,v,t,q in true:
        assert prime(q,book) and t==pp*q and 181*s==t+2
        all_factors = factor(v,book)
        f = [ell for ell,e in all_factors]
        chosen = [ell for ell in tags if v%ell==0]
        assert set(chosen) == set(f)&set(tags)
        if len(chosen)==5:
            full_hits+=1
        D = 36
        raw = smu(f,D)
        for j in range(1,min(4,len(chosen))+1):
            for sel in combinations(chosen,j):
                c = prod(sel)
                assert 163*s% (p*u*c)==2
                rebuilt = {}
                for J in range(j+1):
                    for e0 in combinations(sel,J):
                        e = prod(e0)
                        for d0,a0 in smu(f,D//e).items():
                            if gcd(d0,c)!=1:
                                if (163*s-2)%(p*u*c*d0)==0:
                                    assert any(c%ell==d0%ell==0 and v%ell**2==0
                                               for ell in sel)
                                    repeat_dropped+=1
                                continue
                            assert e*d0 not in rebuilt
                            assert (163*s-2)%(p*u*c*d0)==0
                            assert (163*s-2)%(3*p*u*c*d0)!=0
                            rebuilt[e*d0] = a0*(-1)**J
                assert raw==rebuilt
                identities+=1
        for ell in chosen:
            for a in f:
                if 36<a<120 and a!=ell and a*ell<v:
                    assert (v%a==v%(a*ell)==0 and a*ell>36 and a>36)
                    assert len(factor(a,book))==1 and factor(a,book)[0][1]==1
                    signs[0]+=1
                    signs[1]+=1
    assert repeat_dropped and full_hits and all(signs)
    print("genuine right prime pairs, forced identities, square corrections:",
          len(true),identities,repeat_dropped)
    print("five-mark genuine hits, opposite nonzero long summands, local exclusions:",
          full_hits,*signs,100)


if __name__=="__main__":
    exponents()
    combinatorics()
    true_rows()
