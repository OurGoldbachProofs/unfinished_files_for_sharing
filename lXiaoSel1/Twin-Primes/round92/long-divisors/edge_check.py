"""LD21 exact expansions and local checks; finite derivative diagnostic only."""
from math import gcd, log, fsum, prod
from fractions import Fraction as F

def table(n):
    ds=[[] for _ in range(n+1)]
    ww=[0]*(n+1)
    mu=[0]*(n+1)
    mu[1]=1
    for q in range(1,n+1):
        ds[q].append(q)
        if q>1:
            p=ds[q][1]
            ww[q]=ww[q//p]+p.bit_length()
        for t in range(2*q,n+1,q):
            mu[t]-=mu[q]
            ds[t].append(q)
    return ds,ww,mu

def test(X):
    ds,ww,mu=table(2*X+2)
    def prime(n):
        return len(ds[n])==2
    def pa(t):
        return [p for p in ds[t] if prime(p)]
    use={}
    for n in range(X-1,2*X+3):
        # artificial logs and r=1/2: exp(-t x_p)=2^(-ww[p])
        w=ww[n]
        p=pa(n)
        sg=(-1)**len(p)
        assert sum(mu[d]*2**ww[d] for d in ds[n])==sg*prod(2**ww[q]-1 for q in p)
        def f(d):
            if n==d:return 0.
            y=log(n//d)/log(n)
            return mu[d]*y*log(y)
        derivative = fsum(f(d) for d in ds[n])
        inc = fsum(mu[d]*((log(n//d)/log(n))**1.125-(log(n//d)/log(n))) for d in ds[n])
        if len(p)>=2:
            assert sg*derivative>0 and sg*inc>0
        if prime(n):
            assert derivative==inc==0
        use[n]=(abs(derivative),sg if len(p)>=2 else 0)
    for h in (-2,2):
        sample=[n for n in range(X+1,2*X+1) if prime(n+h)]
        print('h, true rows, both signs +/-, squareful, absolute derivative sum:',h,len(sample),
              sum(use[n][1]>0 for n in sample),sum(use[n][1]<0 for n in sample),
              sum(not mu[n] for n in sample),round(fsum(use[n][0] for n in sample),8))

def local():
    ct=0
    for p in (2,3,5,7,11,13,17,19):
        for h in (-2,2):
            for i in range(6):
                for j in range(6):
                    a,b=F(i,5),F(j,5)
                    clean=sum((1-a*int(n%p==0))*(1-b*int((n+h)%p==0)) for n in range(p))/p
                    cond=sum((1-a*int(n%p==0))*int((n+h)%p!=0) for n in range(p))/(p-1)
                    assert clean==1-(a+b-int(p==2)*a*b)/p
                    assert cond==(1 if p==2 else 1-a/(p-1))
                    ct+=1
    print('local samples',ct)
    for r in (24,50,100,2000):
        assert sum(F(2*(r+i)+1,2**i) for i in range(101)) < 4*r+6
        if r>=50: assert F(4*r+6,200*r)<F(21,1000)
    print('block widths passed')

if __name__=='__main__':
    assert __debug__
    local()
    test(12000)
