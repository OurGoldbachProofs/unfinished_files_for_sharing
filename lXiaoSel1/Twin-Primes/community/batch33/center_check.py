"""B33: exact log enclosures, ramp identities, optional integer diagnostics.
Run with Python 3, assertions enabled. No external data, no writes.
The finite runs are NOT lower bounds for the two open tests.
"""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, log
from collections import Counter
import argparse

assert __debug__


def ln(x, n=28):
    """Rational lower/upper bounds for 0<=log(x)<=log(2)."""
    x = F(x)
    assert 1 <= x <= 2
    y = (x-1)/(x+1)
    z = 2*sum(y**j/j for j in range(1, 2*n, 2))
    return z, z + 2*y**(2*n+1)/((2*n+1)*(1-y*y))


def show(name, lo, hi, digits=14):
    scale = 10**digits
    print(name, (lo*scale).__floor__(), (hi*scale).__ceil__(), 'in 10^-%d' % digits)


def prices():
    a, b = F(1, 7), F(2, 7)
    r0 = F(isqrt(13*10**40//200), 10**20)
    r1 = r0+F(1,10**20)
    assert a < r0 < r1 < b and r0*r0 < F(13,200) < r1*r1
    Jlo = 4*(ln((1-a)/(1-r0))[0]-(r1-a))+F(13,50)*ln(b*(1-r1)/(r1*(1-b)))[0]
    Jhi = 4*(ln((1-a)/(1-r1))[1]-(r0-a))+F(13,50)*ln(b*(1-r0)/(r0*(1-b)))[1]
    wl, wu = 4*(F(1,2)-a)-Jhi, 4*(F(1,2)-a)-Jlo
    l2, u2 = ln(2)
    al, au = 2*l2*wl, 2*u2*wu
    tl, tu = (1-2*u2)*wu, (1-2*l2)*wl
    assert F('1.27574556219') < wl <= wu < F('1.27574556220')
    assert wl > F('1.27') and 0 < al <= au and tl <= tu < 0
    gap = F('2.51174099')-F('1.22')-wu-F('.014')
    assert wu+F('.014') < F('1.29') and gap > F('.00199')
    for name, bounds in [('W0',(wl,wu)), ('A0',(al,au)), ('T0',(tl,tu)),
                         ('A threshold',(al-F('.007'),au-F('.007'))),
                         ('T threshold',(tl-F('.007'),tu-F('.007'))),
                         ('conditional gap',(gap, gap+wu-wl))]:
        show(name,*bounds)
    gamma = F(1,18)
    cl, cu = (x-F(1,4) for x in ln(F(4,3)))
    assert 0 < cl <= cu and gamma*wl > F('.07')
    for name, loss in [('lambda_A',F(0)),('lambda_T',F(1,2))]:
        lo,hi=gamma*(l2-loss)/cu,gamma*(u2-loss)/cl
        assert 0 < lo <= hi <= 1+gamma
        show(name,lo,hi)
    show('deviation in the failed column',gamma*wl,gamma*wu)
    # R96e all-0 versus all-4 prescribed profiles.
    x, y = F('.206'), F('.25')
    dl,du = ln((1-x)/(1-y))
    show('artificial W spread',4*(8*(y-x)-4*du),4*(8*(y-x)-4*dl))


def coeffs(xs):
    a=[1]
    for x in xs:
        a=[v-w for v,w in zip(a+[0]*x,[0]*x+a)]
    return a


def ramp(c, u):
    return sum(t*(u-i) for i,t in enumerate(c) if i<u)


def parts(n,lo=1,kmax=8):
    if not n:
        yield ()
    elif kmax:
        for x in range(lo,n+1):
            for p in parts(n-x,x,kmax-1):
                yield (x,)+p


def shape_checks():
    n0=n1=n2=0
    for n in range(2,21):
        for xs in parts(n):
            k=len(xs)
            c=coeffs(xs)
            mid=ramp(coeffs([2*x for x in xs]),n)
            if k%2: assert mid == (n if k==1 else 0)
            if k==2: assert mid==2*xs[0]
            if k>=3 and 2*xs[-1]>=n: assert mid==0
            if k==4 and 2*xs[-1]<n: assert mid==-2*min(2*xs[0],n-2*xs[-1])
            n0+=1
            for u in range(1,n):
                assert ramp(c,n-u)-(-1)**k*ramp(c,u)==(n if k==1 else 0)
                n1+=1
            # Two arbitrary labelled tags (equal sizes allowed; positions are distinct).
            if k>=3:
                for i,j in combinations(range(k),2):
                    u=(2*n+1)//3
                    b=coeffs([x for l,x in enumerate(xs) if l not in (i,j)])
                    assert ramp(c,u)==ramp(b,u)-ramp(b,u-xs[i])-ramp(b,u-xs[j])+ramp(b,u-xs[i]-xs[j])
                    n2+=1
    print('partitions, paired cutoffs, labelled expansions',n0,n1,n2)


def least_factors(n):
    a=[0]*(n+1)
    for p in range(2,n+1):
        if not a[p]:
            a[p]=p
            if p*p<=n:
                for i in range(p*p,n+1,p):
                    if not a[i]: a[i]=p
    return a


def one_dyad(X):
    """Counts and unnormalized sums; exact p^7 tests, logs only for diagnostics."""
    spf=least_factors(2*X+2)
    for h in (2,-2):
        mass=Counter()
        cnt=Counter()
        for n in range(X+1,2*X+1):
            p=spf[n]; q=n//p
            if p**7<=X or p>=q or spf[q]!=q: continue
            t=log(p)/log(n)
            psi=min(4*t*t,.26) if n<p**7<=n*n else 0.
            G=4*t*(1-t)-psi
            assert 0 <= G <= 1
            m=n+h
            ps=[]
            num=m
            while num>1:
                d=spf[num]
                ps.append(d)
                num//=d
            sqfree=len(ps)==len(set(ps))
            ds=[(1,1)]
            for p1 in sorted(set(ps)):
                ds+=[(d*p1,-v) for d,v in ds]
            Z=sum(v*(1-2*log(d)/log(m)) for d,v in ds if d*d<m)
            if not sqfree:
                key='repeated'
            elif len(ps)==1:
                key='W'
                assert abs(Z-1)<1e-12
            elif len(ps)==2:
                key='A2'
                assert abs(Z-2*log(ps[0])/log(m))<1e-12
            elif len(ps)%2 or ps[-1]**2>=m:
                key='zero'
                assert abs(Z)<1e-12
            else:
                key='T'
                if len(ps)==4:
                    assert abs(Z+4*min(log(ps[0])/log(m),.5-log(ps[-1])/log(m)))<1e-12
            mass[key]+=G*Z
            mass['all']+=G*Z
            cnt[key]+=1
        assert abs(mass['all']-sum(mass[k] for k in ('W','A2','T','repeated'))) < 1e-7
        print(X,h,dict(sorted(cnt.items())), {k:round(mass[k],6) for k in ('W','A2','T','repeated','all')})


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--log2-X',nargs='+',type=int,default=[14,17,19])
    args=parser.parse_args()
    prices()
    shape_checks()
    for e in args.log2_X:
        assert 6<=e<=22
        one_dyad(2**e)
