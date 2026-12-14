"""Directed rational receipts and finite checks; no estimate on individual prime progressions."""
from fractions import Fraction as F
from math import comb
assert __debug__

def lr(x):
    x=F(x)
    assert 1<=x<=2
    z=(x-1)/(x+1)
    s=sum(2*z**j/j for j in range(1,81,2))
    return s,s+2*z**81/(81*(1-z*z))

def integer_ceil(x):return -((-x)//1)
def fmt(x):
    a,b=divmod(x,10**15)
    return str(a)+'.'+str(b).zfill(15)
def report(name,lo,hi):
    print(name,fmt(lo*10**15//1),fmt(integer_ceil(hi*10**15)))

def price():
    # 4/(xy(.5-x-y))=8/(xy) sum_j(2(x+y))^j.
    N=70
    a,b,c,d=map(F,('.09','.099','.14','.20'))
    moments=lambda a,b:[lr(b/a)]+[2*((b**i-a**i)/i,) for i in range(1,N+1)]
    X=moments(a,b);Y=moments(c,d)
    lo=hi=F(0)
    for j in range(N+1):
        for i in range(j+1):
            m=(8<<j)*comb(j,i)
            lo+=m*X[i][0]*Y[j-i][0]
            hi+=m*X[i][1]*Y[j-i][1]
    r=2*(b+d)
    hi+=8*X[0][1]*Y[0][1]*r**(N+1)/(1-r)
    assert F('.57607556114994')<lo<hi<F('.57607556114995')
    report('-Q3 (positive magnitude)',lo,hi)
    u,v=lr(b*(F(1,2)-a)/(a*(F(1,2)-b)))
    assert F('.9400472975688')<8*u<8*v<F('.9400472975689')
    report('Q2',8*u,8*v)

def lhi(x):
    x=F(x);n=0
    while x>2:x/=2;n+=1
    return lr(x)[1]+n*lr(2)[1]
def constants():
    assert -lr(F(7,5))[0]+lhi(1400)/200+F('.404')*F('.7')<-F('.0174')
    assert lhi(F(4,3))+lhi(750)/200-F('.246')*F('1.4')<-F('.0236')
    assert 32*lr(F(4,3))[0]>5+F(10,3)
    assert 2*3*F('3.2')/100<F(1,3)
    for k in (1000,10000,10**6):
        delta=eta=F(1,8*k*k)
        assert F(100,k**3)<delta and 2*delta+eta<F(1,k*k)
        assert 0<delta<F(1,42) and 0<eta<(1-42*delta)/4
        assert min(F('.1')-7*delta/5-eta,F('.5')-19*delta-eta)>F('.099')
        assert F(k,100)>4*lhi(k) or k<10000
    print('two signed wing bounds, Poisson and level margins: pass')

def difference(xs,A):
    return sum((-1)**m.bit_count()*max(0,1-sum(x for j,x in enumerate(xs) if m>>j&1)/A)
               for m in range(1<<len(xs)))
def bcoef(xs):
    y=F(4)*xs[0]*(1-xs[0]) if len(xs)==1 else 8*xs[0]*xs[1] if len(xs)==2 else F(0)
    for m in range(1,(1<<len(xs))-1):
        a=[x for j,x in enumerate(xs) if m>>j&1]
        b=[x for j,x in enumerate(xs) if not m>>j&1]
        w=difference(b,(F(1,2)-sum(a))/4)**2
        assert w==1
        y-=bcoef(a)*w
    return y
def check():
    g=cases=0
    for i in range(90,100):
        for j in [0,*range(140,201,2)]:
            for u in map(F,('1/1200','1/10000000')):
                beta=F(1,2)-u
                xs=[F(i,1000)]+([F(j,1000)] if j else [])
                xs+=[beta-sum(xs)]
                assert xs==sorted(xs)
                assert bcoef(xs)==(-1)**(len(xs)-1)*4*beta*(1-beta)
                g+=1
    for N in range(40):
        for M in range(1,23):
            tot=0
            for v in range(M):
                a=sum((-1)**(j-v)*comb(j,v)*comb(N,j) for j in range(v,M))
                err=abs(a-int(v==N))
                assert err<=comb(M,v)*comb(N,M)
                tot+=err;cases+=1
            assert tot+int(N>=M)<=2**M*comb(N,M)
    print('raw-sign incidence tests and binomial inequalities',g,cases)
if __name__=='__main__':
    price();constants();check()
