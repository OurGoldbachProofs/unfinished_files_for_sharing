"""R97-L16: verify exact mixed union, grant, omission, and recurrence on labelled shapes.
Rational grid on actual primes; all threshold tests in the incidence algebra use exact integers.
This is not a test of the limiting BV estimates."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import isqrt,log,prod

def sub(m):
    a=m
    while True:
        yield a
        if a==0:return
        a=(a-1)&m

def sg(m):return (-1)**m.bit_count()

def check(x,p=None):
    n=len(x);end=(1<<n)-1;N=sum(x)
    h=[0]*(1<<n)
    for i in range(1,end+1):
        q=i&-i;h[i]=h[i-q]+x[q.bit_length()-1]
    stats=Counter()
    @lru_cache(None)
    def margin(S,B):
        v=N-2*h[S]-8*h[B]
        if p:
            A=prod(p[j] for j in range(n) if S>>j&1)
            b=prod(p[j] for j in range(n) if B>>j&1)
            assert (v>0)==(A**2*b**8<prod(p))
        return max(0,v)
    @lru_cache(None)
    def d(S,B,Y):
        return F(sum(sg(a)*margin(S,B+a) for a in sub(Y)),N-2*h[S])
    @lru_cache(None)
    def w(S,Y):
        return d(S,0,Y)**2
    @lru_cache(None)
    def b(S):
        if not S:return F(0)
        A=sum(sg(e)*(F(N-2*h[e],N)**2-1) for e in sub(S))
        return A-sum(b(m)*w(m,S-m) for m in sub(S) if m!=S)
    @lru_cache(None)
    def V(S,R,Y):
        ans=0;gram=0
        for B in sub(R):
            for C in sub(R):
                if B|C!=R:continue
                ans+=sg(B)*sg(C)*d(S,B,Y)*d(S,C,Y)
                gram+=sg(B)*sg(C)*min(margin(S,B),margin(S,C))
        assert ans==sum(sg(R-j)*w(S,j+Y) for j in sub(R))
        if R:
            if ans or gram:
                assert margin(S,0)>4*h[R]
                stats['missing-nonzero']+=1
                if Y==0:stats['empty']+=1
                if R.bit_count()>=2:stats['joint']+=1
                if gram<0:stats['G-']+=1
                if gram>0:stats['G+']+=1
            else:stats['inactive']+=1
        return ans
    def row(T,y):
        exact=0;missed=0
        for E in sub(y):
            if 2*(h[E]+h[T])>=N:continue
            for I in sub(T):
                S=I+E;R=T-I
                if not S:continue
                v=b(S)*V(S,R,y-E)
                exact+=v
                if R:missed+=v
        src=sg(T)*sum(sg(E)*(F(N-2*h[E]-2*h[T],N)**2-1) for E in sub(y) if 2*(h[E]+h[T])<N)
        assert src==exact
        if missed:stats['would-fail']+=1
    for T in range(1,end):
        if margin(T,0)==0:continue
        y=end-T
        stats['full']+=1;row(T,y)
        if T.bit_count()>=4:stats['4+']+=1
        for Y in sub(y):
            if margin(Y+T,0):
                stats['source']+=1;row(T,Y)
    return stats

def prime(p):return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def main():
    total=Counter()
    for shape in ((1,2,3,4,5,9,81),(2,2,3,5,6,7,98),(6,10,11,13,15,22,24),(5,9,12,13,15,17,26)):
        total+=check(shape)
    print('formal',dict(total))
    for a in ('joint','empty','would-fail','4+','G-','G+'):assert total[a]>0
    for h in (-2,2):
        rows=0; T=Counter()
        for v in range(10000001,10020000,2):
            p=(3,5,7,11,v)
            if prime(v) and prime(prod(p)+h):
                T+=check([int(log(x)*(1<<46)) for x in p],p)
                rows+=1
                if rows==12: break
        print('actual',h,rows,dict(T))
        assert rows==12 and T['would-fail']>0 and T['joint']>0
if __name__=='__main__': main()

