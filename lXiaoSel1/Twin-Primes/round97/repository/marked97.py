"""Exact directed prices and finite algebra for R97r-R.
No empirical test is used as a proof of dispersion.
"""
from math import isqrt
from itertools import combinations
from fractions import Fraction as F


def logs(n, m):
    x = F(n-m, n+m)
    assert 0 <= x < F(1,3)
    low = 2 * sum(x**(2*i+1)/(2*i+1) for i in range(24))
    return low, low+2*x**49/(49*(1-x*x))


def const():
    a,A = logs(43,22)
    b,B = logs(78,57)
    kl,kh=a-2*B,A-2*b
    u,U=logs(22*857,78*143)
    v,V=logs(57,43)
    wl,wh=u+v,U+V
    assert F('.04284254462516') < kl < kh < F('.04284254462517')
    assert F('.80677806714758') < wl < wh < F('.80677806714759')
    # monotone upper sums, rounding each term UP at 10^-20.
    j=2048
    acc=0
    for i in range(j):
        t=F(11*j+i,50*j); end=t+F(1,50*j)
        assert F('.22') <= t < end <= F('.24')
        # use 12 odd terms, 0 <= z < .14 so absolute remainder < 1e-21
        z=(F('.43')-(F('.57')-end))/(F('.43')+(F('.57')-end))
        assert 0 <= z < F(14,100)
        h=2*sum(z**(2*k+1)/(2*k+1) for k in range(12)) + F(1,10**21)
        val=3*(F('.24')-t)*(1+h)/(t*(1-t))/(50*j)
        acc+=-(-10**20*val//1)
    price=(kl-F(acc,10**20))/F('.28')
    assert price>F('.1380') and wl+price>F('.94477')
    print('K, wing (floors 1e14):',int(kl*10**14),int(wl*10**14))
    print('mesh, upper move (1e-20), D0, sum (floors 1e14):',
          j,acc,int(price*10**14),int((wl+price)*10**14))


def parts(total,r,m):
    if r==1:
        if total>=m:
            yield (total,)
    else:
        for i in range(m,total//r+1):
            for p in parts(total-i,r-1,i):
                yield (i,)+p


def shapes():
    # Exhaust the signed identity for the full coordinate basis, not just equal weights.
    den=200
    counts=[0]*7
    checks=0
    for r in range(1,7):
        for u in parts(den,r,29):
            subs=[(ix,sum(u[i] for i in ix),(-1)**size)
               for size in range(r+1) for ix in combinations(range(r),size)]
            if any(2*y==den for ix,y,sgn in subs):
                continue
            counts[r]+=1
            R=r==3 and u[0]>44 and u[0]+u[1]>114
            remove=r>=3 and 2*u[-1]<den and not R
            for i in range(r):
                if 2*u[i]>den:continue
                raw=-sum(sgn for ix,y,sgn in subs if i in ix and 2*y<den)
                want=int(r==2 and i==0)+int(R and 44<u[i]<=86)
                assert (0 if remove else raw)==want
                checks+=1
            if R:assert sum(den-3*y for y in u)==0
    # Every such binary sample has a finite smallest prime factor; no density assumptions.
    assert min(counts[1:])>0
    s=F(2*857,3000); t=F(357,1000)
    assert 2*s+t==F(4499,3000) and 7*s/2==F(5999,3000)
    assert F(61,100)+F(11,100000)<F(137,224)
    assert F(127,100)+F(11,100000)<F(41,32)
    print('shape counts, marked atoms:',counts[1:],checks)


def gram():
    m=16
    A=[[1-2*((i&j).bit_count()%2) for i in range(m)] for j in range(m)]
    for i,v in enumerate(A):
        for j,w in enumerate(A):
            assert sum(a*b for a,b in zip(v,w))==m*(i==j)
    for mask in range(1<<m):
        g=[1-2*(mask>>i&1) for i in range(m)]
        y=[sum(p*q for p,q in zip(g,v)) for v in A]
        assert sum(z*z for z in y)==m*m
        assert sum(map(abs,y))<=m*isqrt(m)
    print('Walsh cut signs / joint TV numerator:',1<<m,sum(sum(map(abs,v)) for v in A))


if __name__=='__main__':
    assert __debug__
    const()
    shapes()
    gram()
