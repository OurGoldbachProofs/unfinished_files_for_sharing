"""R97-L24b. Directed rational certificate; The final check uses formal mass lists only."""
from fractions import Fraction as F
from itertools import product
import random
eta=F(1,25); D=F(1185,10000)
r0=F(1,100); r1=F(35,1000); s0=F(89,100); s1=F(99,100)
b0=F(2450,10000); b1=F(2499,10000)
c0=F(14,100); c1=F(17,100)
loq=F(4999,10000)-r1*s1-b1-c1
hiq=F(1,2)-r0*s0-b0-c0
assert eta<loq<hiq<c0<c1<b0
B=(1-b1)/2-F(1,20000)
C=[2*c1,c0+2*hiq,c1+hiq+2*r1,F(1,2)+(1-s0)*r1-(b0+b1)/2+D]
assert max(C)<B
assert 2*B+b1<1 and 2*B+5*b1<2 and B+b1<F(5,8)
print("third range, slots, margins",float(loq),float(hiq),*[float(v) for v in C],float(1-2*B-b1),float(2-2*B-5*b1))
def logbound(x):
    t=(x-1)/(x+1)
    assert 0<=t<=F(1,3)
    lo=2*sum(t**(2*i+1)/(2*i+1) for i in range(24))
    return lo,lo+2*t**49/(49*(1-t*t))
def ceil(a):return -(-a.numerator//a.denominator)
def bound(eta,D,N):
    assert F(2)<D/eta<4
    lo=2*(logbound(F(2))[0]+logbound((D/eta-1)/2)[0] if D/eta>=3 else logbound(D/eta-1)[0])/D
    H=10**18
    g=[0 if i+1<=2*eta*N else ceil(H*logbound(F(i+1)/max(2*eta*N,i))[1]) for i in range(N)]
    a=[H]+[0]*(N-1)
    tail=0
    for k in range(1,13):
        a=[(sum(a[i-j]*g[j] for j in range(i+1))+H*k-1)//(H*k) for i in range(N)]
        if k>=3:tail+=sum(a)
    hi=F(324331,100000)/F(496,1000)*F(tail,H)
    print("D, eta, N, lower, upper, difference, harmonic",float(D),float(eta),N,float(lo),float(hi),float(lo-hi),tail)
    return lo-hi
gap=bound(eta,D,256)
assert gap>F(77,100)
amt=F(77,100)*(r1-r0)*(s1-s0)*(b1-b0)*(c1-c0)*F(3,10)/(b1*c1*hiq)
print("lower floor",float(amt))
assert amt>F(188,10**7)
# Exact finite cut check using formal exponent lists (not actual primes).
U=10**8; delta=9000; cut=U//2-delta
def valid(xs):
    return [B for B in product((0,1),repeat=len(xs)-1)
            if cut-xs[0]<=sum(i*j for i,j in zip(B,xs[1:]))<cut]
rng=random.Random(247)
good=conf=shared=0
for j in range(4,8):
    for k in range(1,4):
        for _ in range(18):
            r=rng.randrange(2000000,3000000)
            y=[1000]+[rng.randrange(12000,25000) for t in range(j-3)]+[r//20]
            y.append(r-sum(y))
            q=cut-r+r//20+500
            b=rng.randrange(24500001,24990000)
            c=rng.randrange(14000001,17000000)
            tags=[b,c,q-b-c]; m=U-r-q
            rest=([b+200] if k>1 and rng.randrange(2) else [])
            more=k-len(rest)
            rest.extend([((m-sum(rest))//more)]*(more-1))
            rest.append(m-sum(rest))
            assert min(tags+rest)>eta*U and sum(y+tags+rest)==U
            ss=valid(y+tags+rest)
            label=(1,1,1)+(0,)*k
            val=lambda q:sum((-1)**sum(B) for B in q)
            fixed=[B for B in ss if B[j-1:]==label]
            assert fixed
            free=sum((-1)**sum(B) for B in product((0,1),repeat=j) if sum(x*i for x,i in zip(y,B))<cut-q)
            assert val(fixed)==-free
            if len(fixed)==len(ss):
                assert val(ss)**2==free**2
                good+=1
            else:
                for R in ss:
                    if R[j-1:]==label:continue
                    cell=lambda i,j:sum(x for x,b,c in zip((y+tags+rest)[1:],fixed[0],R) if (b,c)==(i,j))
                    assert cell(0,0)>=2*delta-y[0] and min(cell(1,0),cell(0,1))>eta*U/3
                conf+=1
                shared+=int(len(ss)>1)
print('formal lists, isolated and interference',good,conf,shared)
