"""LD70. One pointwise balance for true tagged forces and the two far partners.
    py -3 -B partners70.py       (integer/rational certificate, no third-party modules)
"""
from tag68 import F, GRID, c, d, K, phi, theta, curve, err, lg, up, down, cost, prices, record, ROUND
from pathlib import Path
from hashlib import sha256
from itertools import combinations
assert sha256(Path(__file__).with_name('tag68.py').read_bytes()).hexdigest().startswith('7cd17236')
N=GRID
S=10**10
T=10**19
D=int(S*S*d)
C=int(c*S)
assert N==10000 and D==S*S*d and C==S*c
G=curve()[1]
lo=[down(S*a) for a in G[:4800]]+[S]*(N+4)
hi=[min(S,up(S*(a+err))) for a in G[:4800]]+[S]*(N+4)
def th(i,j):
    x=theta(F(i,N),j//250) if i<2500 else c
    assert S*x==int(S*x)
    return int(S*x)
b=[0]*(N+4)
l=[th(i,i) for i in range(N+4)]
h=[th(i+1,i) for i in range(N+4)]
def level(i):return 19 if i<1700 else 18
def bank():
    val=F(0); n=[0]*3
    for i in range(1250,2500):
        cat=0 if 15*(i+1)<=2*N else 1 if i<1700 else 2
        b[i]=max(0,l[i]**2+D*(i>=2000)-hi[i+1]**2)
        n[cat]+=int(b[i]>0)
        assert 10*b[i]<=S*S
        val+=F([605,461,336][cat]*b[i],1000*S*S)*(lg(F(i+1,i))+lg(F(N-i,N-i-1)))
    return val,n
def misses():
    value=cnt=hits=0
    for i in range(1250,2000):
        for j in range(i,2500):
            cur=b[i]*(100*(j+1)>level(i)*(N-i-1))+b[j]*(100*(i+1)>level(j)*(N-j-1))
            if not cur:continue
            cnt+=1
            q=l[i]+l[j]-C
            r=max(0,lo[i]+lo[j]-hi[i+j+2])
            assert q>=0
            loss=cur-q*q-r*r
            if loss>0:
                hits+=1
                assert j>=2000
                den=S*S*i*j*(N-i-j-2)*(1+(i==j))
                value+=(T*N*loss+den-1)//den
    return F(value,T),cnt,hits
def far3():
    # Width 5/10000; the last coordinate uses both box endpoints of x+y.
    m=5;cnt=0;floor=10**12;at=None
    for i in range(2060,N//3+1,m):
        for j in range(i,(N-i)//2+1,m):
            k=N-i-j
            a=max(j,k-2*m)
            q=l[i]+l[j]-C
            assert q>0 and a>=2500
            r0=lo[i]+lo[j]+lo[a]-S-hi[i+j+2*m]
            r1=hi[i+m]+hi[j+m]+hi[k]-S-lo[i+j]
            u0=hi[i+m]+hi[j+m]-lo[i+j]
            u1=hi[i+m]+hi[k]-S
            assert i+a>=4800 and i+j+a>4800
            v=hi[i+m]**2+u0**2+u1**2+max(abs(r0),abs(r1))**2
            available=q*q+D+max(r0,-r1,0)**2-max(b[i:i+m])-max(b[j:j+m])
            m0=available*10**10//v
            if m0<floor:floor=m0;at=(i,j)
            cnt+=1
    return floor,at,cnt
def summary(x):
    # R for |x|=2,3,4 with all coordinates >=.206, each coordinate (lo,hi)
    m=len(x)
    p=sum(lo[a] for a,b in x)+(1-m)*S
    q=sum(hi[b] for a,b in x)+(1-m)*S
    for (a,b),(i,j) in combinations(x,2):
        p+=S-hi[b+j]
        q+=S-lo[a+i]
    assert p<=q
    return max(0,p,-q)**2
def far4():
    n=1000
    price=cnt=hits=full=0
    for i in range(206,n//4+1):
        for j in range(i,(n-i)//3+1):
            for k in range(j,(n-i-j-4)//2+1):
                r=n-i-j-k
                assert r-3>=k+1 and r-3>=n//4
                x=(10*i,10*i+10);rest=((10*j,10*j+10),(10*k,10*k+10),(10*r-30,10*r))
                r4=summary((x,)+rest)
                v=lo[10*i]**2+r4
                for m in [1,2]:
                    for z in combinations(rest,m):
                        v+=summary((x,)+z)
                # Q positive; no mixed pairs on the short arm
                assert l[10*i]+l[10*j]+l[10*k]-2*C>0
                q=h[10*i+9]+h[10*j+9]+h[10*k+9]-2*C
                gap=r4-q*q-D
                cnt+=1
                if gap<=0:continue
                hits+=1
                full+=int(40*gap>=7*v)
                tie=6 if i==k else 2 if i==j or j==k else 1
                price+=T*n*min(7*v,40*gap)//(40*S*S*tie*(i+1)*(j+1)*(k+1)*r)
    return F(price,T),cnt,hits,full
def toys():
    from functools import lru_cache
    X=2**18; P=[0]*(2*X+3)
    for a in range(2,len(P)):
        if not P[a]:
            for i in range(a,len(P),a):P[i]=a
    @lru_cache(None)
    def idx(p):return ((p**5000).bit_length()-1)//9
    def shape(n):
        a=[]
        while n>1:
            p=P[n];n//=p;a.append(idx(p))
        return a[::-1]
    @lru_cache(None)
    def r(x):
        z=S
        for k in range(1,len(x)+1):
            for t in combinations(x,k):
                z+=(-1)**k*(S-lo[sum(t)])
        return z
    @lru_cache(None)
    def aux(x):
        z=C
        for k in range(1,len(x)+1):
            for t in combinations(x,k):
                v=sum(t)
                z+=(-1)**k*(C-th(v,max(t)))
        return z
    def cc(x):
        return (-1)**len(x)*(sum(r(t)**2 for k in range(len(x)+1) for t in combinations(x,k))-2*S*S)
    for h0 in (-2,2):
        ns=[0]*6
        for n in range(X+1,2*X+1):
            if P[n+h0]!=n+h0:continue
            rem=n;ok=True
            while rem>1:
                p=P[rem]
                rem//=p
                if rem%p==0:ok=False;break
            if not ok:continue
            x=shape(n)
            if len(x) not in (2,3,4) or sum(x)<N:continue
            i=x[0];q=aux(tuple(x));a=r(tuple(x));j=len(x)
            ns[j-2]+=1
            pay=0
            if j<=3:
                for k,t in enumerate(x):
                    if b[t] and 100*min(x[:k]+x[k+1:])>=level(t)*(N-t):
                        pay+=b[t]
            c0=q*q+D*(i>=2000)
            cap=0
            if j==3 and i<2000 and pay:
                k=x[1]
                m=l[i]+l[k]-C
                t=max(0,lo[i]+lo[k]-hi[i+k+2])
                cap=max(0,pay-m*m-t*t)
            ns[3]+=int(cap>0)
            V=0
            if i>=2060 and j>=3:
                ns[j+1]+=1
                for k in range(j):
                    for t in combinations(x[1:],k):V+=r((i,)+t)**2
                assert cc(x)+cc(x[1:])==(-1)**j*V
            if j==2:assert (not pay) or a*a+pay<=c0
            if j==3:assert 40*(pay-cap)+7*V<=40*(c0+a*a)
            if j==4:
                b4=min(c0,a*a)
                v4=min(7*V,40*(a*a-b4))
                assert 0<=v4<=7*V and 40*(a*a-b4)>=v4
        print('toy',h0,ns)
def main():
    f,n=bank(); fee,m,r=misses()
    print('force and shortfall',n,m,r,down(f*10**14),up(fee*K*10**14))
    r3=far3()
    print('three',r3)
    assert r3[0]>=175*10**7
    p4,*count=far4()
    print('four',count,down(p4*K*10**14))
    semi=prices(G)[0]
    front=K*(semi-d+F(record[2],ROUND))-cost()
    charge=f-K*fee
    print('net force',down(charge*10**14),'old base',down(front*10**14))
    total=F('5.3721869580514487')-front-charge
    print('two bounds',up(total*10**14),up((total-K*p4)*10**14))
    toys()
if __name__=='__main__':main()