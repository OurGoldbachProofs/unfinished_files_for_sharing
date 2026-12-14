"""R97e. Exact rational rounding of the signed incidence allowance;
and pointwise tests including repeated labels. No distribution theorem
is tested by a finite sample.  Use CPython, asserts enabled."""
from fractions import Fraction as Q
from math import log
from hashlib import sha256
assert __debug__
def ceil(a,b):return -(-a//b)
M=10**4
N=10**6
R=10**20
P=10**16
assert N%1000==0
rho=[R]*(M+1)
rolling=M*R
for j in range(M+1,16*M+1):
    rho.append(min(rho[-1],ceil(rolling,j)))
    rolling+=rho[j]-rho[j-M]

# exponents s counted in 3N-ths. Unit price 8/c * (1-v) * rho(s-1)/s.
for b in (200,110):
    e=a=0
    end=470 if b==200 else 475
    counts=[0]*4
    for j in range(N//100+1,end*(N//1000)+1):
        ds=[48*N,300*N-600*j,100*N-175*j,150*N-285*j]
        x=min(ds)
        counts[ds.index(x)]+=1
        assert x+600*j<=300*N and 12*x+2100*j<=1200*N and 20*x+5700*j<=3000*N
        s=x-3*N*b//100
        assert s>=3*N*335//100
        t=((s-3*N)*M)//(3*N)
        price=ceil(P*800*(N-j+1)*3*rho[t],N*R*s)
        e+=price
        a+=price*(1+int(182*(N//1000)<j<=206*(N//1000)))
    K=Q(3243310,10**6)
    point=4*K*Q(500-end,1000)
    g=Q('3.916959907991')
    w=Q('.79392356427062')
    if b==200:
        assert a<1044*P//10000 and point==Q('.3891972')
        assert w-point-Q(a,P)>Q('.30032')
        assert g-point-Q(e,P)>Q('3.42336')
    else:
        assert a<382*P//10000 and point==Q('.324331')
        assert w-point-Q(a,P)>Q('.43139')
    print(b,end,counts,"charges (1e-16):",e,a,"upper edge",point,
          "W floor",w-point-Q(a,P),"bare floor",g-point-Q(e,P))

# X=2^17; Y=7, mark primes Y<r<=Y^2, touched primes Y<p<=181.
# Only the thresholds change. On the genuine n+h prime sample use
# additive integral log proxies for testing exact polynomial identities.
X=1<<17
spf=list(range(2*X+4))
for i in range(2,1000):
    if spf[i]==i:
        for j in range(i*i,len(spf),i):
            if spf[j]==j:spf[j]=i
def primes(n):
    out=[]
    while n>1:
        p=spf[n]
        n//=p
        out.append(p)
    return out
Y=7
D=181
rs=set(i for i in range(Y+1,Y*Y+1) if spf[i]==i)
AY=sum(Q(1,i-1) for i in rs)
def bill(ps):
    c={p:round(10**8*log(p)) for p in set(ps)}
    L=sum(c[p] for p in ps)
    fac=[(0,1)]
    for w in c.values(): fac+=[(a+w,-sgn) for a,sgn in fac]
    f=Q(sum(sgn*max(0,L-2*a)**2 for a,sgn in fac),L*L)
    return f,{p:Q(4*x*(L-x),L*L) for p,x in c.items()}
for h in (-2,2):
    cnt=[0]*8
    digest=sha256()
    for n in range(X+1,2*X+1):
        if spf[n+h]!=n+h or spf[n]<=Y:continue
        ps=primes(n)
        f,wt=bill(ps)
        k=len(ps)
        cnt[min(3,k)-1]+=1
        touched=[p for p in wt if p<=D]
        cnt[3]+=int(len(touched)>=2)
        cnt[4]+=int(any(p in rs and n%(p*p)==0 for p in touched))
        cnt[5]+=int(k==2 and not touched)
        cnt[6]+=int(k>=3 and ps[0]>D)
        if k==1:assert f==1
        if k==2:assert f==wt[ps[0]]
        for full in (0,1):
            def b(p):return -2 if full and 23<p<=53 else 1
            u=1 if not full or ps[0]<=23 else (-2 if ps[0]<=53 or k%2 else 1)
            C=0
            for p in touched:
                A=AY-(Q(1,p-1) if p in rs else 0)
                nu=sum(n//p%r==0 for r in rs if r!=p)
                assert nu==len((rs&set(ps))-{p})
                C+=b(p)*wt[p]*(1-nu/A)
            if k==2 and touched:assert u*f==C
            if k==2 and not touched:assert u==1
            top=int(k==2 and not touched)*f
            score=int(k>=3)*(u*f-C)
            assert u*f==score+C+top+(1-3*full)*int(k==1)
            cnt[7]+=int(k>=3 and score!=0)
            digest.update((str(n)+" "+str(score)+"\n").encode())
    assert min(cnt[0:6])>0 and cnt[7]>0
    print(h,cnt,digest.hexdigest())
