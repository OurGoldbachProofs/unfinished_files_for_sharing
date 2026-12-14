"""Composite calibration: exact rational enclosures and a finite true-prime replay.
Run py -3 -B composite_check.py in a copy retaining the local R87 layout."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib, runpy, contextlib, io
from math import factorial as fact, log, fsum
from array import array
from functools import lru_cache

edge = Path(__file__).resolve().parents[2]/"round87"/"literature"/"edge_mix.py"
assert hashlib.sha256(edge.read_bytes()).hexdigest().startswith('8641c9d2')
with contextlib.redirect_stdout(io.StringIO()):
    r87=runpy.run_path(str(edge))
clo,chi=r87['clo'],r87['chi']
u,s,j,br=r87['u'],r87['s'],r87['j0'],r87['br']
delta=Q(1,u)
theta=Q(j,u)
# log(t/(1-t)), rational enclosure by atanh.
def F(t,k):
    z=2*t-1
    J=160
    e=2*abs(z)**(2*J+1)/((2*J+1)*(1-z*z))
    assert e<Q(1,10**45)
    return (2*sum(z**(2*i+1)/(2*i+1) for i in range(J))+
            sum(1/(i*(1-t)**i) for i in range(1,k)))
def W(high,k):
    return ((F(Q(170,1000),k)-F(Q(161,1000),k)+
             F(Q(460,1000),k)-F(Q(206,1000),k))/2+
            F(high,k)-F(Q(460,1000),k))
b0=W(theta,2)-1
assert 0<b0<Q('.14') and W(Q(1,2),2)<Q('1.24')
M=W(Q(1,2),1)-1
C0=(1-theta)*b0
UC0=-b0+2*(1-theta)*(W(theta,3)-1)
C1=C0+delta*UC0
kappa=Q(7,2)*delta
# Neumann tail after first order + replacing moving integral by delta*C0.
rad1=kappa**2/(1-kappa)+Q(7,2)*5*delta**2+2*delta**2/(1-delta)**3+Q(1,10**40)
assert rad1<Q('.00000033')
# Lam_11 and Lam_inf are both included. Rounded cap for powers of ten.
lo,hi=(M-C1-rad1)/clo,(M-C1+rad1)/chi
assert Q('-.13815758')<lo<hi<Q('-.13815724')
# Truncated d-side model error: no factor 2^s.
tv=3*u*s*s*br/(1-br)
ir=7*Q(u-s+2,fact(s-j))
rem=kappa**12/(1-kappa)
assert tv<Q(12,10**43) and tv+ir+rem<Q(5,10**42)
print('m C0 UC0 C1 radius',*[float(x) for x in (M,C0,UC0,C1,rad1)])
print('lambda bracket',float(lo),float(hi))
print('TV k-1 Neumann total',*[float(x) for x in (tv,ir,rem,tv+ir+rem)])

# Finite true-prime test. Any bounded lam works here; do not use this
# rounded representative for the asymptotic model-matching error.
lam=-.138157409
X=2**18
L=log(X)
N=2*X+2
def cut(num,den):
    y=round(X**(num/den))
    while (y+1)**den<=X**num: y+=1
    while y**den>X**num: y-=1
    return y
B,D,G,U=[cut(i,u) for i in (j,s,5000,u-j)]
v1,v2,v3,v4=[cut(i,1000) for i in (161,170,206,460)]
spf=array('I',[0])*(N+1)
lpf=array('I',[0])*(N+1)
mu=array('b',[1])*(N+1)
for p in range(2,N+1):
    if spf[p]: continue
    for n in range(p,N+1,p):
        if not spf[n]: spf[n]=p
        lpf[n]=p
        mu[n]=0 if (n//p)%p==0 else -mu[n]
def prime(a): return a>1 and spf[a]==a
def divs(n):
    d=[1]
    while n>1:
        p=spf[n]
        c=len(d)
        t=1
        while n%p==0:
            t*=p
            n//=p
            d.extend(d[k]*t for k in range(c))
    return d
def v(n):return log(n)/L
def vm(n):return v(spf[n]) if n>1 and spf[n]==lpf[n] else 0.
def w(p):return float(p>v4)+.5*float(v1<p<=v2 or v3<p<=v4)
def b(a):return -1. if a==1 else w(a) if prime(a) else 0.
a0=[0.]*(B+1)
c0=[0.]*(B+1)
for a in range(1,B+1):
    aa=divs(a)
    a0[a]=fsum(mu[a//r]*b(r) for r in aa)/(1-v(a))
    c0[a]=fsum(a0[r] for r in aa)
    assert abs(c0[a])<=3
    assert abs((1-v(a))*c0[a]+fsum(vm(t)*c0[a//t] for t in aa)-b(a))<1.e-10
def c(a):
    if a<=B:return c0[a]
    if a>U or not prime(a):return 0.
    return (lam if a<=G else 1-lam)/(1-v(a))
@lru_cache(None)
def coeff(d):
    if lpf[d]>U:return 0.
    x=fsum(c(a)*mu[d//a] for a in divs(d))
    if d<=B:assert abs(x-a0[d])<1.e-10
    return x
print('X,B,D,G,U',X,B,D,G,U)
for y in [cut(1,u),cut(14,100)]:
    for h in [2,-2]:
        nr=gn=comp=edgeRows=pp=pure=0
        worst=0.
        short=long=residual=0.
        for n in range(X+1,2*X+1):
            if not prime(n+h) or spf[n]<=y:continue
            nr+=1
            ds=divs(n)
            q=lpf[n]
            r=n//q
            low=fsum(coeff(d)*v(n//d) for d in ds if d<=D)
            high=fsum(coeff(d)*v(n//d) for d in ds if d>D)
            full=low+high
            short+=low
            if q>U:
                gn+=1
                if r>B:
                    edgeRows+=1
                    assert B<r<=2*(B+1)
                    continue
                if r>1 and not prime(r):comp+=1
                assert high==0
                err=abs(full-b(r)-(v(n)-1)*c0[r])
                assert err<1.e-10
                worst=max(worst,err)
            else:
                long+=high
                direct=fsum(c(a)*vm(n//a) for a in ds)
                assert abs(full-direct)<1.e-10
                if any(c(a) and n//a>1 and vm(n//a) and not prime(n//a) for a in ds):
                    pp+=1
                    continue
                if prime(r) and r<q:
                    if r>G:
                        edgeRows+=1
                        continue
                    pure+=1
                    assert r>B
                    assert abs(full-1)<5/L
                else:assert abs(full)<1.e-10
        assert all(x>0 for x in (gn,comp,edgeRows,pp,pure))
        print('floorY,h,N,giant,composite cofactor,edges,powers,balanced,maxerr',
              y,h,nr,gn,comp,edgeRows,pp,pure,worst)
