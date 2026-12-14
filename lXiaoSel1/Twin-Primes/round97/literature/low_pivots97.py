"""L18. True squarefree rows and exact finite inequalities; not a density test."""
from math import isqrt,prod,factorial
from fractions import Fraction as F
from itertools import combinations

def test(f):
    assert len(set(f))==len(f)>=3
    n=prod(f)
    p=f[0]
    sharp=occ=paired=0
    for i in range(1<<(len(f)-1)):
        a=prod(v for j,v in enumerate(f[1:]) if (i>>j)&1)
        b=n//(p*a)
        s=(-1)**i.bit_count()
        sharp+=s*(int(a*a<n)-int(p*p*a*a<n))
        if a<b*p and b<a*p:
            assert a>1 and b>1
            assert (a*a<n and (p*a)**2>n)
            assert (b*b<n and (p*b)**2>n)
            if len(f)%2:
                assert s==(-1)**(len(f)-1-i.bit_count())
            occ+=1
            paired+=s
    assert paired==sharp and occ%2==0
    if len(f)%2==0:assert not sharp
    return sharp,occ

def true_rows():
    X=2**17
    N=2*X+3
    spf=list(range(N))
    for p in range(2,isqrt(N)+1):
        if spf[p]==p:
            for r in range(p*p,N,p):
                if spf[r]==r:spf[r]=p
    for h in (-2,2):
        row=inc=pos=neg=mixed=0
        for n in range(X+1,2*X+1):
            if spf[n+h]!=n+h:continue
            f=[]
            a=n
            while a>1:
                f.append(spf[a])
                a//=spf[a]
            if len(set(f))!=len(f) or len(f)<3:continue
            A,U=test(f)
            row+=1;inc+=U;pos+=(A>0);neg+=(A<0);mixed+=(len(f)%2 and U>abs(A))
        print('h, rows, incidences, positive, negative, mixed odd:',h,row,inc,pos,neg,mixed)

def exphi(x):
    assert 0<x<2
    return sum(x**i/factorial(i) for i in range(20))+2*x**20/factorial(20)

def explow(x):
    assert 0<x<2
    return sum(x**i/factorial(i) for i in range(20))

if __name__=="__main__":
    assert F('0.44')*exphi(F('.82'))<1
    assert explow(F('1.73'))>F('5.6')
    assert explow(F('.7'))>2
    true_rows()
    L=(3,5,7,11,13,17,19,23,29,31,37,41,43,101,211,503,1009,3001,10007)
    assert all(all(p%j for j in range(2,isqrt(p)+1)) for p in L)
    data=[test(x) for x in combinations(L,5)]
    print('five primes: rows, positive, negative, mixed:',len(data),sum(a>0 for a,u in data),sum(a<0 for a,u in data),sum(u>abs(a) for a,u in data))
    assert min(a for a,u in data)<0<max(a for a,u in data)
