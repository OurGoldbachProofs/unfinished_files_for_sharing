"""R91b. Exact incidence, CRT fibre, and additive energy checks. Not a power bound."""
from math import gcd,isqrt
from collections import Counter
from fractions import Fraction as F


def projected(p,r,S,T,k0,b0):
    m=p-1
    assert m%r==0
    u=Counter(s%r for s in S);v=Counter(t%r for t in T)
    # Use exact rational overlaps, or sqrt(uv) times a common sqrt(2)
    step=1 if all(isqrt(a*b)**2==a*b for a in u.values() for b in v.values()) else 2
    assert all(isqrt(step*a*b)**2==step*a*b for a in u.values() for b in v.values())
    score={}
    for d in range(1,r):
        vv=Counter()
        for x,a in u.items():
            for y,b in v.items():vv[(y-d*x)%r]+=isqrt(step*a*b)
        score[d]=vv
    bad=[d for d,vv in score.items() if sum(t*t>=step*k0*k0 for t in vv.values())>=b0]
    print('p,r; threshold, count; empirical directions:',p,r,k0,b0,len(bad),bad[:10])
    edges=0
    # These coefficient matrices have determinant coprime to m. Include non-unit entries.
    for A,B,C,D in [(2,3,1,2),(1,2,3,1),(2,1,3,2),(3,1,2,1)]:
        delta=A*D-B*C
        if gcd(delta,m)>1 or not all(x%r for x in [A,B,C,D]):continue
        inv=pow(delta,-1,m)
        for u0,v0 in [(0,0),(1,2),(m//3,m-1),(-9,2)]:
            ij={ (inv*(D*(s-u0)-B*(t-v0))%m,
                  inv*(A*(t-v0)-C*(s-u0))%m)  for s in S for t in T}
            assert len(ij)==len(S)*len(T)
            assert all((A*i+B*j+u0)%m in S and (C*i+D*j+v0)%m in T for i,j in ij)
            edges+=len(ij)
            # Columns for D/B and rows for C/A.
            for R,I,J,K,pos in [(C,D,A,B,0),(D,C,B,A,1)]:
                d=I*pow(K,-1,r)%r
                fac=max(gcd(I,m),gcd(K,m))
                line=Counter(e[pos] for e in ij)
                byb=Counter()
                for ix,deg in line.items():
                    b=((R-d*J)*ix+v0-d*u0)%r
                    assert step*deg**2<=fac**2*score[d][b]**2
                    byb[b]+=deg
                assert max(byb.values())<=min(max(u.values())*len(T),max(v.values())*len(S))
                if d not in bad:
                    assert sum(deg>=fac*k0 for deg in line.values())<=(m//r)*(b0-1)
    print('offset/incidence checks (each axis):',edges)


def energy(p,S,T):
    m=p-1
    f=Counter((s-s1)%m for s in S for s1 in S); h=Counter((t-t1)%m for t in T for t1 in T)
    def byord(L):
        x=Counter()
        for i,a in L.items():x[m//gcd(i,m)]+=a
        return x
    a=byord(f);b=byord(h);phi=byord(Counter(range(m)))
    rhs=sum(F(a[u]*b[u],phi[u]) for u in phi)
    energies=[sum(f[(i*l)%m]*v for i,v in h.items()) for l in range(m) if gcd(l,m)==1]
    assert rhs==F(sum(energies),len(energies))
    print('energy p, min, max, exact average:',p,min(energies),max(energies),rhs)


p,r=1019,509
S={x+y*r for x in range(16) for y in range(2)}
T={x+y*r for x in range(16) for y in range(2)}
projected(p,r,S,T,16,6)
energy(p,S,T)
T={x for x in range(32)}
projected(p,r,S,T,15,7)
energy(p,S,T)
p,r=389,97
S={x+y*r for x in range(8) for y in range(1 if x&1 else 4)}
T={x+y*r for x in range(8) for y in range(4 if x&1 else 1)}
projected(p,r,S,T,8,4)
energy(p,S,T)
# Near-square subgroup: every unit gives the same maximal energy.
p=257
H=set(range(0,256,16))
energy(p,H,H)
assert all({a*b%256 for b in H}==H for a in range(1,256,2))

