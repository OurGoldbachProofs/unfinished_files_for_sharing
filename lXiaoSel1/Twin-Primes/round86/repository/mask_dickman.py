"""Directed rational enclosure for the physical Maynard mask.
Independent of all external programs. No numerical quadrature and no Lean.
"""
from fractions import Fraction as F
from math import ceil,floor
def enclose(order=128):
    # Rows give coefficients of rho(n-u) on u in [0,1], lower/upper.
    z=[F(1)]+[F(0)]*order
    lows={1:z}; highs={1:z}
    for n in range(2,8):
        for C in (lows,highs):
            row=[F(0)]
            for k in range(order):
                row.append((C[n-1][k]+k*row[-1])/(n*(k+1)))
            C[n]=row
        tail=F(4**n)*F(2,3)**(order+1)
        lows[n][0]=lows[n-1][0]-sum(highs[n][1:])-tail
        highs[n][0]=highs[n-1][0]-sum(lows[n][1:])
        assert 0<lows[n][0]<=highs[n][0]<=1
    def rho(x):
        n=ceil(x)
        u=n-x
        lo=sum(v*u**k for k,v in enumerate(lows[n]))
        hi=sum(v*u**k for k,v in enumerate(highs[n]))+4**n*F(2,3)**(order+1)
        assert hi>=lo>0
        return lo, hi
    return rho
def fmt(pair):
    D=10**16
    a,b=floor(pair[0]*D),ceil(pair[1]*D)
    def s(x):
        return ('-' if x<0 else '')+'%d.%016d'%divmod(abs(x),D)
    return s(a)+' .. '+s(b)
def subtract(x,y):return x[0]-y[1],x[1]-y[0]
def product(x,c):
    a,b=x[0]*c,x[1]*c
    return min(a,b),max(a,b)
def check(order):
    rho=enclose(order)
    h=F(74,1000); X0=F(1,2); X1=7*h
    def cut(s,c):
        return subtract(rho(s/h),product(rho(s/h-1),(c-s)/s))
    for c in [F(1),F(1,2),F(0)]:
        missed=subtract(cut(X1,c),cut(X0,c))
        full=product(missed,-1)
        gate=tuple(1+v for v in full)
        print("K",order,"c",c,"missed",fmt(missed),"deleted",fmt(full),"gate",fmt(gate))
        assert (full[1]<0 if c==1 else full[0]>0)
        assert full[1]-full[0]<F(1,10**15)
if __name__=='__main__':
    for K in (128,180):check(K)
