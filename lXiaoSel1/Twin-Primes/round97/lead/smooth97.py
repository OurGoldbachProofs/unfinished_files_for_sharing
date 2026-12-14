"""R97r, finite checks. Standard library; run py -3 -B smooth97.py (not -O).
The asymptotic upper/lower estimates are not measured by this replay.
"""
from fractions import Fraction as F
from math import factorial, gcd, log, exp, sin, pi, fsum
from pathlib import Path
from hashlib import sha256
from itertools import product
import sys
ld=Path(__file__).resolve().parents[1]/'long-divisors'
assert sha256((ld/'reclaim52.py').read_bytes()).hexdigest().startswith('0375b378')
sys.path.insert(0,str(ld))
from reclaim52 import floor_rough, K, GRID, DEN

def down(x): return x.numerator//x.denominator
def up(x): return -down(-x)
def cert():
    delta=F(1,10**12); s=delta/2; eta=F(1,250); sig=F(1,1000)
    b,d,a=F('.2057'),F('.3048'),F('.48')
    top=0; w={}
    for i in range(3050,1999,-1):
        v=floor_rough(i)
        if v>top:
            w[F(i,GRID)]=F(v-top,DEN)
            top=v
    assert len(w)==992 and min(w)==b and max(w)==d
    assert 1-2*d*sum(w.values())/K>F('.8')
    # Enclose the LD52 slope recursion independently at scale 10^25.
    D=10**25; p=q=D; yl=yh=0; t=0
    for i,m in sorted(w.items()):
        yl+=down((i-t)*p); yh+=up((i-t)*q)
        p-=up(2*m*yh/K); q-=down(2*m*yl/K)
        t=i
        assert F(4*D,5)<p<=q<=D and 0<yl<=yh
    rlo=F(yl,q)-d; rhi=F(yh,p)-d
    assert F('.0538592721842383')<rlo<rhi<F('.0538592721842384')
    S=K*(1-1/(2*(a+rlo))); loss=K*25*s/(2*(1-5*s)**2)
    assert S>F('.20570236725') and loss<F('2.03e-11') and S-loss>F('.20570236722')
    # r=2, pi>3, first width delta/2, B<=2.
    c2=10/delta/(1-5*s)
    def cost(j): return 4*K*c2**2/(F('.2')*(1-F(1,32)))*F(4,120*3)*2*F(2,5)**j*F(5,3)
    assert cost(90)<F('3.81e-10') and S-loss-cost(90)>F('.2057023668')
    # 993 bad intervals; 0.69 < log2 < .70 from atanh.
    assert a+delta+3*eta<F('.5') and 2*sig<eta and 4*sig<F('.04')-delta
    assert 1-a-delta>F('.5') and 2*delta<min(eta,a-d)
    l0=2*sum(F(1,j*3**j) for j in (1,3,5))
    loss2=8*(len(w)+1)*delta/(sig**3*l0); good=2*l0/(3*eta)
    assert loss2<12<115<good
    print('knots, S down, loss up, S-loss-cost90 down (1e16)',len(w),
          down(S*10**16),up(loss*10**16),down((S-loss-cost(90))*10**16))
    print('cost J up, 1e18',[(j,up(10**18*cost(j))) for j in (75,80,85,90)])
    print('loss/triple up, sieve down (1e6)',up(loss2*10**6),down(good*10**6))
    for r in range(1,16):
        assert factorial(r)**2<=factorial(2*r+1)
        for m in range(1,80):
            p=F(1)
            for i in range(m):
                p*=F(2*r+3+2*i,2*(i+1))
            from math import comb
            assert p<=comb(m+r+1,r+1)

def cube(x): return max(x,0)**3
def bump(x):
    # 12 times E(x-U[0,1]-U[0,2])_+.
    return cube(x)-cube(x-1)-cube(x-2)+cube(x-3)

def diff(y):
    u=[(0,1)]
    for t in y:
        u += [(x+t,-s) for x,s in u]
    return u
def pivots():
    # Smaller formal scale; 2-uniform law only. Keep total exactly 1000.
    knots=[210,290,480]; wt=[1,2,7]
    A=[sum(bump(a-x)*m for a,m in zip(knots,wt)) for x in range(1001)]
    good=bad=live=0
    dg=sha256()
    for j in range(2,6):
        for y in product((1,2,3),repeat=j):
            r=sum(y)
            for gap in range(0,r+4):
                q=480-gap
                D=sum(s*bump(gap-t) for t,s in diff(y))
                for z in (0,76,114,204,289,470):
                    m=1000-q-r
                    if z>=m: continue
                    args=(m,) if not z else (z,m-z)
                    if min(args)<=18: continue
                    reject=any(a-r-3<=u+i<=a for u,_ in diff(args) if 0<u<m
                               for i in (0,q) for a in knots)
                    if reject: bad+=1; continue
                    U=sum(s*A[t] for t,s in diff(y+(q,)+args))
                    assert U==-7*D
                    good+=1; live+=(U!=0); dg.update(('%d,'%U).encode())
    print('pivot kept,rejected,live,digest',good,bad,live,dg.hexdigest())
    assert bad and live

def crt():
    k=0; nz=0
    for D,E,T,h in product(range(1,24,2),range(1,24,2),(1,3,5,13),(-2,2)):
        n=sum(x%D==0 and (T*x+h)%E==0 for x in range(1,2*D*E,2))
        assert n==(gcd(E,T*D)==1)
        k+=1; nz+=n
    print('odd CRT pairs,compatible',k,nz)

def finite():
    X=65536; N=2*X+2
    sp=list(range(N+1))
    for p in range(2,int(N**.5)+1):
        if p==sp[p]:
            for k in range(p*p,N+1,p):
                if sp[k]==k: sp[k]=p
    om=bytearray(N+1); O=bytearray(N+1); mu=[0,1]; R=[0]*(N+1)
    for n in range(2,N+1):
        p=sp[n]; m=n//p
        O[n]=O[m]+1; om[n]=om[m]+(m%p!=0)
        mu.append(0 if m%p==0 else -mu[m])
    # A finite substitute at integer exponent resolution with 2 uniforms.
    for d in range(1,int(X**.48)+1):
        t=round(1000*log(d)/log(X))
        v=mu[d]*sum(bump(a-t)*m for a,m in ((210,1),(290,2),(480,7)))
        for n in range(d,N+1,d): R[n]+=v
    den=R[1]**2
    for h in (-2,2):
        k=0; sq=[0]*20; sg=[0]*20
        for n in range(X+1,2*X+1):
            if sp[n+h]!=n+h: continue
            k+=1
            sg[om[n]]+=(-1)**O[n]*R[n]**2
            sq[om[n]]+=R[n]**2
        assert all(abs(sum(sg[i:]))<=sum(sq[i:]) for i in range(20))
        print('toy h,rows,den,signed,absolute by distinct order',
              h,k,den,sum(sg),sq[1:7])
if __name__=='__main__':
    cert(); pivots(); crt(); finite()
