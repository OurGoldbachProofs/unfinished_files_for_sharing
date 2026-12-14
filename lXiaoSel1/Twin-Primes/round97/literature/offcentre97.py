"""R97-L23. Directed rational certificate; flags and actual finite rows are diagnostics."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import random
eta=F(29,4000); r0=F(1,40); r1=F(251,10000)
s0=F(97,100); s1=F(98,100); half=F(1,2)
z1=half-r0*s0; w=r1+3*eta
assert z1==F(47575,100000)
cost=[w+2*z1,12*w+7*z1,20*w+19*z1]
assert all(y-x>F(1,10000) for x,y in zip(cost,[1,4,10]))
assert half-(1-s0)*r1>F(499,1000) and half-(1-s1)*r0+F(1,10000)<half
print("Maynard costs",*(float(c) for c in cost))
def logbound(x):
    t=(x-1)/(x+1)
    assert 0<=t<=F(1,3)
    lo=2*sum(t**(2*i+1)/(2*i+1) for i in range(24))
    return lo,lo+2*t**49/(49*(1-t*t))
lo=2*logbound(F(2))[0]/(3*eta)
assert lo>F(637,10)
def ceil(a):return -(-a.numerator//a.denominator)
# Round every harmonic bin and each Dirichlet convolution up, including k=1.
N=64; H=10**18
g=[ceil(H*logbound(F(i+1)/max(2*eta*N,i))[1]) for i in range(N)]
a=[H]+[0]*(N-1)
tail=0
for k in range(1,69):
    a=[(sum(a[i-j]*g[j] for j in range(i+1))+H*k-1)//(H*k) for i in range(N)]
    if k>=5:tail+=sum(a)
hi=F(324331,100000)/F(499,1000)*F(tail,H)
assert hi<59 and lo-hi>4
print("directed lower/upper",float(lo),float(hi),"upper harmonic numerator",tail)
# Three fractions suffice on the larger bin. Bound each probability down.
left=s1; prob=F(1); B=10**10
for a,b in [(26,28),(30,38),(49,54)]:
    assert left*F(b,100)<eta/r1
    left*=1-F(a,100)
    prob*=F(isqrt(B*B*(100-a)//100)-isqrt(B*B*(100-b)//100)-1,B)
assert left<eta/r1 and 1-s0<eta/r1 and prob>F(2,100000)
print("Palm fractions, probability floor",float(left),float(prob))
assert 4*(r1-r0)*(s1-s0)*prob>F(8,10**11)
# Coarea determinants for two and three windows.
def det(M):
    if not M:return 1
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in M[1:]]) for i,a in enumerate(M[0]))
piv=[[1,0,0],[1,1,0],[1,0,1]]
assert abs(det(piv))==1
for s,r in product(range(2),repeat=2):
    assert abs(det([c+[0] for c in piv]+[[1,s,r,1-2*s]]))==1
# Constructed near-complement: 11 may be empty. Tiny twin flips need a fourth pivot.
N=10**9; delta=70000; t=1; rng=random.Random(2305)
for _ in range(300):
    u=rng.randint(2,300); b=N//2-delta-1
    # valid integer subset sums equal b for cutoff b+1 and smallest t=1
    y=[t,b-u,u,u,b,N-1-2*b-u]
    assert sum(y)==N and min(y)==1
    S={1,2}; R={4}; T={1,3}; rest={1,2,3,4,5}
    assert not S&R
    assert all(sum(y[i] for i in C)==b for C in (S,T,R))
    flips=S^T
    assert sum(y[i] for i in flips)<delta/100
    assert sum(y[i] for i in (rest-(S|R))-flips)>delta
print("three/four determinants",1,4,"11 empty",300)
# True input identity only, with a finite auxiliary cut. No asymptotic window claimed.
X=2**18; M=2*X+3; spf=list(range(M))
for p in range(2,isqrt(M-1)+1):
    if spf[p]==p:
        for v in range(p*p,M,p):
            if spf[v]==v:spf[v]=p
for h in [-2,2]:
    ok=bad=ss=0
    for n in range(X+1,2*X+1):
        if spf[n+h]!=n+h:continue
        m=n; P=[]
        while m>1:
            p=spf[m];m//=p
            if m%p==0:P=[];break
            P.append(p)
        if len(P)<3:continue
        # Small part is the least label or the first two; tag q is any later prime.
        p=P[0]; dd=[1]
        for r in P[1:]:dd.extend([d*r for d in dd])
        sig=lambda i:(-1)**i.bit_count()
        valid=[i for i,d in enumerate(dd) if d**20<n**9<=(d*p)**20]
        val=sum(sig(i) for i in valid)
        assert val==sum(sig(i)*((d**20<n**9)-((p*d)**20<n**9)) for i,d in enumerate(dd))
        for j in range(1,len(P)-1):
            for iq in range(j,len(P)):
                q=P[iq]; sub=[i for i in valid if i>>(j-1)==1<<(iq-j)]
                if not sub: continue
                loc=sum(sig(i)*(((q*d)**20<n**9)-((q*d*p)**20<n**9)) for i,d in enumerate(dd[:1<<(j-1)]))
                assert sum(sig(i) for i in sub)==-loc
                if len(sub)==len(valid):
                    ok+=1; ss+=val*val
                    assert val*val==loc*loc
                else:bad+=1
    assert ok>0 and ss>0 and bad>0
    print("finite h, isolated / other / square",h,ok,bad,ss)
