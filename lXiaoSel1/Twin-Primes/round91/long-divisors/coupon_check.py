"""LD16: algebraic finite checks; not a verification of an asymptotic."""
from fractions import Fraction as F
from math import isqrt
from itertools import product

def sieve(n):
    sp = list(range(n+1))
    for p in range(2,isqrt(n)+1):
        if sp[p]==p:
            for v in range(p*p,n+1,p):
                if sp[v]==v:
                    sp[v]=p
    return sp

def log_bds(n):
    # log n = r log 2 + 2 atanh((n-2^r)/(n+2^r))
    # y <= 1/3, discarded series <=2 y^(2K+1)/(1-y^2)
    r=n.bit_length()-1
    def b(y,K=10):
        a=2*sum(y**j/j for j in range(1,2*K,2))
        return a,a+2*y**(2*K+1)/(1-y*y)
    lo,hi=b(F(1,3))
    a,z=b(F(n-2**r,n+2**r))
    return r*lo+a,r*hi+z

def arith():
    N=10000
    primes=sieve(N)
    scale=10**10
    Dlo=Dhi=0
    for p in range(3,N+1):
        if primes[p]!=p: continue
        m=(p-1)*(p-2)
        a,b=log_bds(p)
        Dlo+=int(scale*a/m)
        Dhi+=1+int(scale*b/m)
    # for n>N: sum log n/((n-2)(n-1))
    # <= integral from N of log t/(t-2)^2 dt
    # <= (1+log N)/(N-2) by parts
    A,B=log_bds(N)
    lo,hi=F(Dlo,scale),F(Dhi,scale)+(B+1)/(N-2)
    Hlo=sum(scale//v for v in range(1,N+1))
    Hhi=Hlo+N
    gold,ghigh=F(Hlo,scale)-B-F(1,N),F(Hhi,scale)-A
    a,b=log_bds(2)
    first,last=lo-ghigh-b,hi-gold-a
    assert F(859,1000)<lo<hi<F(861,1000)
    assert F(-412,1000)<first<last<F(-409,1000)
    assert hi-F(9,10)*a<F(1,4)
    print('D, b intervals:',*(float(x) for x in (lo,hi,first,last)))

def lengths(n,sp):
    # positive integral artificial log p; additive on products
    lab={}
    while n>1:
        p=sp[n]
        lab[p]=lab.get(p,0)+1
        n//=p
    return [p.bit_length() for p in lab],sum(p.bit_length()*e for p,e in lab.items()),max(lab.values())

def main():
    arith()
    X=12000
    sp=sieve(2*X+2)
    A=F(49,100)
    for h in (-2,2):
        samples=repeat=0
        totals=[0]*5
        for n in range(X+1,2*X+1):
            if sp[n+h]!=n+h:continue
            samples+=1
            lab,T,r=lengths(n,sp)
            repeat+=r>1
            # exact count of k draws by coverage DP, including blank labels
            probs={0:1}
            choices=[(1<<i,y) for i,y in enumerate(lab)]+[(0,T-sum(lab))]
            sets=[(1,0)]
            for y in lab:sets+=[(-u,t+y) for u,t in sets]
            for k in range(1,7):
                nxt={}
                for bits,c in probs.items():
                    for x,y in choices:
                        nxt[bits|x]=nxt.get(bits|x,0)+c*y
                probs=nxt
                all_marks=(1<<len(lab))-1
                val=probs.get(all_marks,0)
                assert val==sum(u*(T-t)**k for u,t in sets)
                if k==1:continue
                den=100*T
                cut=49*T
                left=right=0
                for u,t in sets:
                    # k(k-1) int_0^A (1-a)^(k-2)(a-t/T)_+ da
                    x=t*100
                    upper=den-max(cut,x)
                    piece=k*(den-x)*upper**(k-1)-(k-1)*upper**k
                    right+=u*piece
                    if x<cut:
                        z=den-cut
                        left+=u*((den-x)**k-z**k-k*z**(k-1)*(cut-x))
                assert 0<=val<=T**k and val*100**k==left+right
                if len(lab)>k: assert val==0
                totals[k-2]+=val
        print('h, rows, repeated, integral coverage k=2..6:',h,samples,repeat,totals)
    # endpoints in (4) at the two constant profiles and first displacement
    for k in range(2,31):
        A=F(49,100)
        left=k*(1-(1-A)**(k-1))
        right=k*(1-A)**(k-1)
        assert left+right==k
        w=F(1,2)
        shift=k*(k-1)*(w**k/(k-1)-w**k/k)
        assert shift==w**k

if __name__=="__main__":
    assert __debug__
    main()
