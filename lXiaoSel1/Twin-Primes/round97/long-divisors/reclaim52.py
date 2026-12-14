"""LD52. Integer directed certificate, standard library only; run py -3 -B reclaim52.py."""
from fractions import Fraction as F
from math import factorial as fac

H = 10**27
DEN = 10**11
GRID = 10000
K = F(324331,100000)
T = F(9257198354,10**10)
q25, q265, q279 = F(1,4), F(265,1000), F(279,1000)

def down(x): return x.numerator//x.denominator
def up(x): return -down(-x)
def divup(x,y): return (x+y-1)//y
def fp(x): return '%.13f' % float(x)  # display only
def lg(x,upper=False):
    if x<1: return -lg(1/x,not upper)
    v=(x-1)/(x+1)
    assert 0<=v<=F(1,3)
    s=0
    for j in range(40):
        z=2*H*v**(2*j+1)/(2*j+1)
        s+=up(z) if upper else down(z)
    if upper: s+=up(2*H*v**81/(1-v*v))
    return F(s,H)

M=104
a=h=0
A=[]
for j in range(1,M+1):
    h+=F(1,j)
    a=(h+a)/2
    A.append(up(H*a/(j+1)))
def three(x):
    z=(1-3*x)/(1-2*x)
    s=0
    for c in reversed(A): s=c+divup(s*z.numerator,z.denominator)
    assert 0<=z<=F(2,3)
    return F(up(s*z*z+H*z**(M+2)/(1-z)),H)

J=24
B=[fac(i) for i in range(J+1)]
for _ in range(3):
    B=[sum(B[i-j]*fac(j) for j in range(i+1)) for i in range(J+1)]
def four(x):
    if x>=q25: return F(0)
    y=(1-4*x)/x
    s=sum(F(b,fac(i+3))*(-y)**i for i,b in enumerate(B))
    return s*y**3/(24*x)
def rough(x):
    assert F(1,5)<=x<=q279
    u,v=min(x,q25),max(x,q25)
    return T + 2*lg(q265*(2-5*v)/(v*(2-5*q265)))+F(16,5)*lg((5-8*u)/(12*u))
def floor_rough(i):
    t=F(i,GRID)
    x=min(t,q279)
    q=K*(three(x)+four(x)+lg(t*(1-x)/(x*(1-t)),True))
    return max(0,down(DEN*(rough(x)-q)))

def main():
    tab={i:floor_rough(i) for i in range(2000,3051)}
    for i in (2000,2050,2060,2100,2120,2150,2200,2300,2400,2500,2650,2700,2790,2900,3000,3040,3050):
        x=F(i,GRID)
        print(i,fp(rough(x)) if i<=2790 else '-',tab[i])
    im=max(tab,key=tab.get)
    assert im==2057 and tab[im]==100700039774 and tab[2120]>10**11
    print('peak',im,tab[im])
    table={}
    last=0
    for i in reversed(tab):
        w=max(0,tab[i]-last)
        if w: table[i]=w
        last+=w
    assert sum(table.values())==tab[im]
    lo=hi=0
    wl=wh=H
    d=0
    for i,w in sorted(table.items()):
        lo+=(i-d)*wl//GRID
        hi+=divup((i-d)*wh,GRID)
        wl-=up(2*w*hi/(K*DEN))
        wh-=down(2*w*lo/(K*DEN))
        assert 0<lo<=hi and H>=wh>=wl>0
        d=i
    d=F(d,GRID)
    rl=F(lo,wh)-d
    rh=F(hi,wl)-d
    print('jumps, end, r scaled floor/ceil',len(table),d,down(10**16*rl),up(10**16*rh))
    assert d==F(381,1250) and len(table)==992
    assert down(10**16*rl)==538592721842383 and up(10**16*rh)==538592721842384
    print('radius',fp(F(1,2)-rl))
    for i in (447,450,460,475,480,490,500):
        a=F(i,1000)
        S=K*(1-1/(2*(a+rl)))
        z=(d+rh)/(a+rh)
        print(i,'lower S, lower S/(1+z^2)',down(S*10**11),down(S/(1+z*z)*10**11))
if __name__=='__main__':
    main()