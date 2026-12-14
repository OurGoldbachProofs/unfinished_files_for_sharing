"""Exact arithmetic checks for the B65 inverse-window interface.

These are finite phase, smoothing, and exponent checks, not prime dispersion.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod

def crt(a, m, b, n):
    assert gcd(m, n) == 1
    return a + m * ((b-a)*pow(m, -1, n) % n)

def tent(t):
    return max(F(0), 1-abs(t))

def pwin(c, radius):
    return sum(tent((k-c)/radius) for k in range(c.__floor__()-2-radius.__ceil__(),
                                                 c.__ceil__()+3+radius.__ceil__()))

def exact_phase_and_windows():
    phase_n = windows = misses = hits = 0
    for r1,r2,D1,ys in [(5,7,11*13*17,[19*23,23*29,19*31]),
                        (7,5,13*17*19,[23*29,29*31,23*37]),
                        (5,11,7*13*19,[17*23,23*29,17*37])]:
        s0 = pow(r2,-1,6)
        for D2 in ys:
            L0 = D1*D2
            if gcd(L0,6*r1*r2)>1 or gcd(D1,D2)>1:
                continue
            x1 = (2*pow(r1,-1,D1)-s0)*pow(6,-1,D1)%D1
            x2 = (2*pow(r2,-1,D2)-s0)*pow(6,-1,D2)%D2
            z0 = crt(x1,D1,x2,D2)
            A = (-2*(r2-r1)*pow(6*r1*r2,-1,D1))%D1
            B = ((2-s0*r2)*pow(D1,-1,6*r2))%(6*r2)
            C = (6*r2)*A + D1*B
            mod = 6*r2*D1
            co = gcd(C,mod)
            q0 = mod//co
            C0 = C//co % q0
            shift = (F(s0)-F(2,r2))/(6*L0)
            assert (F(C0*pow(D2,-1,q0),q0)+shift+F(z0,L0)).denominator==1
            # Taking n=b*d*m tests numerical reduction, not a primality assumption.
            db=[1]+[p for p in range(7,40) if D1%p==0]
            bb=[1]+[p for p in range(17,40) if D2%p==0]
            for d,b,N,J0 in product(db,bb,[29,511,15001],[37,1621,z0]):
                h=b*d
                y=D2//b
                qq=q0//gcd(q0,d)
                C1=(C0*d//gcd(q0,d))%qq
                for m in [-7,-1,0,1,13]:
                    assert (F(C0*h*m*pow(D2,-1,q0),q0)-
                            F(C1*m*pow(y,-1,qq),qq)).denominator==1
                    phase_n += 1
                theta = F(C1*pow(y,-1,qq),qq)+h*(F(J0,L0)+shift)
                theta_phys = h*F(J0-z0,L0)
                assert (theta-theta_phys).denominator==1
                period = F(N*h,L0)
                peak = pwin(theta,period)
                literal = pwin(theta_phys,period)
                assert peak==literal
                out = peak/h-F(N,L0)
                if peak==0:
                    assert out==-F(N,L0)
                    misses += 1
                else:
                    hits += 1
                windows += 1
    assert hits and misses
    return phase_n, windows, misses, hits

def mobphi(n):
    k=n
    mu,ph=1,n
    for p in range(2,n+1):
        if k%p:
            continue
        k//=p
        if k%p==0:
            return 0,1
        ph-=ph//p
        mu=-mu
    return mu,ph

def selberg():
    out=[]
    for D in (7,13,32,60):
        ds=[a for a in range(1,D+1) if gcd(a,6)==1 and mobphi(a)[0] !=0]
        G=sum(F(1,mobphi(a)[1]) for a in ds)
        lam={}
        for a in ds:
            mu,ph=mobphi(a)
            Ga=sum(F(1,mobphi(c)[1]) for c in ds if a*c<=D and gcd(a,c)==1)
            lam[a]=F(mu*a,ph)*Ga/G
        assert lam[1]==1
        assert sum(lam[a]*lam[b]/lcm(a,b) for a,b in product(ds,repeat=2))==1/G
        out.append(len(ds))
    return out

def exponents():
    sig=F(".984099")
    d1=F(".602306")
    q0=F(".618207")
    qmin=F(".6089")
    j=2*d1-sig
    v=F(".001")
    err=q0/2+2*v
    assert j==F(".220513")
    assert qmin-j==F(".388387")
    assert qmin-d1==F(".006594")
    assert q0/2+d1-sig==F("-.0726895")
    assert err+d1==F(".9134095")
    assert err+d1+F(".009303")==F(".9227125")
    assert (F(".9841")+2*F(".593"))/2==F("1.08505")
    assert F(".9841")+F(".10095")==F("1.08505")
    assert F(5,6)*6==5
    return tuple(float(x) for x in (j,err,err+d1,err+d1+F(".009303"),q0/2+d1-sig))

if __name__=="__main__":
    print("phases/windows/off-arc/on-arc", *exact_phase_and_windows())
    print("Selberg supports", *selberg())
    print("exponents", *exponents())
