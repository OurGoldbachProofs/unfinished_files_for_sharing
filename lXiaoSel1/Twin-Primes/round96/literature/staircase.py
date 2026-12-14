"""R96-L3. Signed small-cut prices, directed rational limits. Python 3."""
from fractions import Fraction as F
from math import factorial as fac
assert __debug__
N=10_000
Q=10**30
# lower and upper for rho(i/N), respectively
lo=[Q]*(N+1); hi=[Q]*(N+1)
h0=Q*N; l0=Q*(N-1)
for i in range(N+1,16*N+1):
    a=l0//(i-1)
    b=-(-h0//i)
    assert 0<=a<=b<=hi[-1]
    lo.append(a); hi.append(b)
    h0+=hi[i]-hi[i-N]
    l0+=lo[i]-lo[i-N+1]
def gu(i):
    if 123*i<=100*N: return Q*123//100
    return -(-N*hi[max(0,i-N)]//i)
def gl(i):
    if 123*i<=100*N: return Q*123//100
    return N*lo[max(0,i-N)]//i
def ix(t):
    n=t*N
    assert n.denominator==1
    return int(n)
def loglo(t):
    z=(t-1)/(t+1)
    assert 0<z<1
    return 2*sum(z**(2*j+1)/(2*j+1) for j in range(80))
assert (1-loglo(F(2))-3*loglo(F('1.275'))+F('.55'))/F('3.55')<F('.038')
assert (F('.566')+F('.038'))/2<=F('.302')
# log 2 < .694 (atanh remainder ratio <= 1/9)
assert loglo(F(2))+3*F(1,3)**161 < F('.694')
assert F(1)+F('.694')+F('.57')<=F('.566')*4
assert hi[ix(F('2.55'))]*1000<132*Q

assert F('.562')/(F('.249')-F(1,50))<F('2.46')
assert hi[4*N]*100 < Q
from functools import lru_cache
G=[gu(i) for i in range(9*N+1)]; g=[gl(i) for i in range(9*N+1)]
assert all(s[i+1]<=s[i] for s in [G,g] for i in range(9*N))
@lru_cache(None)
def q(D,up):
    # positive t-cell interval endpoints, bracket monotonicity, integer scales
    if up:
        a=sum((i+1)**2*(G[2*i]-g[i+1+D]) for i in range(D))
        b=sum((i+1)**2*(N*(hi[N+2*i]-lo[i+1+D])-(D-N-i-1)*g[i+1+D]) for i in range(D-N))
    else:
        a=sum(i**2*max(0,g[2*i+2]-G[i+D]) for i in range(D))
        b=sum(i**2*max(0,N*(lo[N+2*i+2]-hi[i+D])-(D-N-i)*G[i+D]) for i in range(D-N))
    assert min(a,b)>=0
    return F(N*a+b,N**4*Q)
# Normal expense J
S=[0]*(14*N+1)
T=0
for i in range(14*N-1,-1,-1):
    T+=2*hi[i]
    S[i]=T+S[i+1]
def charge(v,tag):
    # common D_i choices as delta_i * 10000
    if tag=='M': steps=[50,100,140,170,190,205,215,220,225,227,228,229,230,231,232,233,234,235,236,237,238]
    if tag=='I': steps=[50,100,140,170,190,210,225,235,245,250,252,254,255,256,257,258,259,260,261,262,263]
    if tag=='II':steps=[50,100,150,200,250,275,300,310,320,325,330,332,333]
    last=disc=0; best=None
    for i in steps:
        D=i*v; d=F(i,N)
        if tag=='II':
            lam=min((F('12.5')-16*d)/91,(F('.5')-d)/F('3.55'))-F(1,100000)
            assert 16*(d+F('.5'))+91*lam<F('20.5') and d+F('.5')<F(8,15)
            assert (F('.5')-d)>F('3.55')*lam
            c=F('.302')
        else:
            k=19 if tag=='M' else 17
            lam=min(F('.1')-F('1.4')*d,F('.5')-k*d)-F(1,100000)
            assert 7*d+5*lam<F('.5') and k*d+lam<F('.5') and F('.5')-d>5*lam
            c=F('.284')
        assert 2*d<lam and lam>F(1,v)
        w=c/lam
        if last:
            assert w>=last
            disc+=(w-last)*q(D0,False)
        D0=D;last=w
        if D<N: continue
        short=8*(w*q(D,True)-disc)/v**2
        normal=8*F('.284')/v*(F(S[D],N**2*Q)+F(32,fac(14)))+F(28,fac(v//2-7))
        item=(normal+short,i,normal,short)
        if not best or item<best: best=item
    assert best[1]==steps[-1]
    return best
# The last column is only a pricing interface with LD36; pass other caps directly if needed.
caps={50:51346047,55:55698642,60:59631584,65:63204951,70:66468947,75:69465546,80:72230015,90:77177612,100:81503353}
def up(x):return -(-x*10**12//1)
def dn(x):return x*10**12//1
for v,cap in caps.items():
    for tag in ('M','I','II'):
        e,i,n,s=charge(v,tag)
        floor=4-F(8,v)-e-F(cap,10**9)
        print(v,tag,i,*map(up,(n,s,e)),dn(floor))

