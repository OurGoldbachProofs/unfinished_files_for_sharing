"""R97-L1. Directed constants for rough true quotient occupancy. Python 3.10+."""
from fractions import Fraction as F
from math import isqrt
from itertools import combinations_with_replacement
Q=10**18
K=F('3.24331')
def loglo(x):
    z=(x-1)/(x+1);assert 0<z<1
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(45))
def floor(x):return x*10**10//1
def omega():
    n=20000
    hi=[0]*n;s=n*Q
    for i in range(n,6*n):
        s+=hi[i-n]
        hi.append(-(-s//i))
    t=max(hi[5*n:])
    print('omega[5,6) ceil',t)
    assert 1000*t<562*Q
def low(t,z):
    assert 2<t/z<4
    return (2/t)*loglo(t/z-1)
def bad(z):
    return K*(F('.562')/z-1-loglo(1/z-1))
def main():
    omega()
    a=[]
    for i in range(400):
        l,r=F(i,6000),F(i+1,6000)
        a.append(low((F('.56')-r)/(1-r),F('.17')/(1-r))-bad(F('.17')/(1-l)))
    vals=[min(a)]+[low((F('.6')-b)/(1-b),F('.19'))-bad(F('.19')) for b in [F(2,15),F('.17')]]+[low(F('.5'),F('.18'))-bad(F('.18'))]
    print('floors x1e10',list(map(floor,vals)))
    assert all(x>F(y,1000) for x,y in zip(vals,[530,605,461,336],strict=True))
    for l in (54,55,56):
        lam=F(l,100)
        # x in 1/40..1/20, u in .054.. .070
        assert F(1,40)+F('.054')*F(39,40)>F(1,15)
        assert F(1,20)+F('.07')*F(19,20)<F(2,15)
        assert F('.054')>F(1,19)
        print('lambda, floor gain x1e10',l,floor(4*F(1,40)*F('.016')*F('.605')*(4*lam*F('.93')-2)))
    assert F('.54')*(8*F('.17')*F('.86')-2*F('.14'))>F('.48')
    assert 2-F('.56')*(4-8*F('.17'))>F('.48')
    routing()
    finite()
def routing():
    # 1/10 grid in the scaled weights (i.e. 1/150 in exponents).
    count=rare=0
    for m in range(10,26):
      for c,b,a in combinations_with_replacement([0]+list(range(11,28)),3):
        if 100*a>19*(150-m) or a+3*b+m>90:continue
        count+=1
        if max(a+m,a+b)<=40:continue
        rare+=1
        assert a>0 and a+m+2*b<=90
        if c:
            if m<=20:
                s=min(m,c)
                M=m+b+c-s; r,t=a,s
            else:
                M=a+b;r,t=m,c
        else:
            M=a;r,t=max(m,b),min(m,b)
        assert M<=40 and r>=t
        assert max(2*r,r+2*t)<=min(60,90-M)
    print('placement trials, outside largest pair',count,rare)
def finite():
    # Illustrative widened labels, not a test of the limiting threshold.
    X=2**18
    f=list(range(2*X+4))
    for p in range(2,isqrt(len(f)-1)+1):
        if f[p]==p:
            for m in range(p*p,len(f),p):f[m]=min(f[m],p)
    for h in (-2,2):
        rows=[0,0,0]
        for d in [3,5,7,11,13,15,17,21]:
            for m in range(X//d+1,2*X//d+1):
                if f[d*m+h]!=d*m+h or f[m]**100*d**19<=X**19: continue
                l=m; n=0; repeat=False; y=0
                while l>1:
                    repeat|=(y==f[l]);y=f[l];l//=y;n+=1
                if repeat: continue
                rows[min(2,n-1)]+=1
        print('actual',h,'P1,P2,other',rows)
if __name__=='__main__':main()
