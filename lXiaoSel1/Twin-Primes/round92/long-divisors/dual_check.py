"""LD17. Rational and integer checks. No fit from finite X."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import product

def boundaries():
    c=F(6,25)
    p0=F(3,5)
    assert p0*(1-p0)==c==(1-p0)*(2*p0-F(3,5))
    assert 2*p0-1==F(13,5)-4*p0==F(1,5)
    assert (1-p0)*(243*p0-61)/146<F(233,1000)
    assert 304-486*p0>0
    vertices=((F(207,389),F(207,389)),(F(19,35),F(18,35)),(p0,1-p0))
    for p,s in vertices:
        assert p>=s and p+s>=1
        assert 10*p+5*s<=8 and 243*p+146*s<=207
        assert 7-12*p-2*s<=0 and p+s<=F(16,15)
        assert (1-p)*(1-s)<=c and F(3,2)*p+s-F(1,2)<1
        assert 1+F(3,2)*(s-p)<=1
        t=2*p-1
        # the high block of (4.11) before and after expansion
        diag=p+s-1+F(3,2)*s+2*t-1
        small=F(7,64)*(3*p-2*s-7*t)
        assert diag==(10*p+5*s-8)/2
        assert diag+small==(243*p+146*s-207)/64
    print("vertices",vertices,"worst",c)

def crt():
    rows=0
    for d,e in product(range(1,43,2),repeat=2):
        if gcd(d,e)!=1:continue
        for h in [-2,2]:
            r=(e-h*pow(d,-1,e))%(2*e)
            assert [j for j in range(1,2*e,2) if (d*j+h)%e==0]==[r]
            for t in [-2,-1,1,3]:
                assert (t*r-t*e+t*h*pow(d,-1,e))%(2*e)==0
            rows+=1
    print("odd CRT rows",rows)

def data(n):
    # artificial but additive lengths for log p
    v=n
    exps=[]
    for i in range(2,isqrt(n)+1):
        if v%i: continue
        num=0
        while v%i==0:
            v//=i
            num+=1
        exps.append((i,num))
    if v>1:exps.append((v,1))
    z=sum(p.bit_length()*e for p,e in exps)
    rad=sum(p.bit_length() for p,e in exps)
    lam=rad if len(exps)==1 else 0
    sig=(-1)**len(exps)
    subsets=[(1,0)]
    for p,e in exps:
        subsets+=[(-u,t+p.bit_length()) for u,t in subsets]
    def R(a):return sum(u*max(a-x,0) for u,x in subsets)
    for a in range(z+1):
        assert R(a)==lam+sig*R(rad-a)
    out={}
    for k in [2,3,4,7]:
        direct=sum(u*(z-x)**k for u,x in subsets)
        # integrate each linear piece independently, multiplied by k(k−1)
        integ=0
        for a in range(z):
            x,y=z-a,z-a-1
            A=R(a)
            B=R(a+1)-A
            integ+=k*(A+B*x)*(x**(k-1)-y**(k-1))-(k-1)*B*(x**k-y**k)
        assert integ==direct
        out[k]=(direct,integ)
    return out,rad!=z

def verify():
    X=1800
    rows={n:data(n) for n in range(X-1,2*X+3)}
    for h in (-2,2):
        tall=[0,0,0]
        totals=[]
        for k,j in [(2,3),(4,4),(7,7)]:
            x=y=0
            for n in range(X+1,2*X+1):
                A,r=rows[n]
                B,s=rows[n+h]
                if (k,j)==(2,3):
                    tall[0 if n%2==0 else 1 if (r or s) else 2]+=1
                x+=A[k][0]*B[j][0]
                y+=A[k][1]*B[j][1]
            assert x==y>0
            totals.append(x)
        assert sum(tall)==X
        print(h, "even / odd repeated / odd sf",tall, "integer sums",totals)

if __name__=="__main__":
    assert __debug__
    boundaries()
    crt()
    verify()
