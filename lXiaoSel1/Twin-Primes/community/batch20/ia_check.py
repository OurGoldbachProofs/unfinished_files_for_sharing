"""Batch 20. Exact IA tests and Euler bounds; dyadic rows are illustrations only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, log, prod

def sieve(n):
    s=bytearray([1])*(n+1); s[0:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytes((n-i*i)//i+1)
    return s

def positive(a): return max(a,0)

def bound(m,v):
    i=int(m); j=i+1
    def g(i,j): return (m-i)*(j-m)
    assert v>=g(i,j)
    while True:
        a,b=i,j
        if i>0 and 2*m<=i+j:
            a-=1
            def Q(x): return m-x+(b-m)*(x-a)*(x-a-1)/((b-a)*(b-a-1))
        else:
            b+=1
            def Q(x): return (m-a)*(x-j)*(x-j-1)/((j-a)*(j-a+1))
        assert g(a,b)>g(i,j)
        if v<=g(a,b): break
        i,j=a,b
    contacts=[n for n in range(b+4) if Q(n)==positive(m-n)]
    assert set((i,j,a,b)).issubset(contacts) and 3<=len(contacts)<=4
    assert all(Q(x)>=positive(m-x) for x in range(b+4))
    f=(v-g(i,j))/(g(a,b)-g(i,j))
    D=(1-f)*g(i,j)/(j-i)+f*g(a,b)/(b-a)
    assert Q(0)+(Q(1)-Q(0))*m+(Q(2)-2*Q(1)+Q(0))*(m*m+v-m)/2==D
    return D,b

def IA():
    nb=nc=n3=0
    for i in range(1,31):
        m=F(i,6); t=m-int(m)
        for e in (0,1,2,4,7,10,17,25,34,53):
            v=t*(1-t)+F(e,8)
            D,b=bound(m,v)
            nb+=1
            if b>12: continue
            lo=m; hi=F(-1)
            for a,j in combinations(range(13),2):
                if a<=m<=j and (m-a)*(j-m)<=v:
                    T=(m-a)*(j-m)/(j-a)
                    hi=max(hi,T); lo=min(lo,T)
            for a,j,k in combinations(range(13),3):
                # inverse Vandermonde at equality of the variance bound
                w=[(v+(m-r)*(m-s))/((d-r)*(d-s)) for d,r,s in ((a,j,k),(j,k,a),(k,a,j))]
                if min(w)>=0:
                    n3+=1
                    T=sum(p*positive(m-n) for p,n in zip(w,(a,j,k)))
                    hi=max(hi,T); lo=min(lo,T)
            assert (lo,hi)==(t*(1-t),D)
            nc+=1
        for c in [F(2),F(5,2),F(3),F(4),F(5)]:
            j=int(1+c*m); w=m*(j-c*m)/j; y=m*(1+c*m-j)/(j+1)
            assert w>=0 and y>=0 and 1-w-y>=0
            assert j*w+(j+1)*y==m and j*(j-1)*w+j*(j+1)*y==c*m*m
            assert bound(m,m+(c-1)*m*m)[0]==m*(1-w-y)
            theta=1+c*m-j
            assert w+y==m/(1+c*m)+m*theta*(1-theta)/(j*(j+1)*(1+c*m))
    for e in (-1,0,1):
        u=[(3+e*x)*F(1,12) for x in (1,-3,3,-1)]
        assert sum(u)==1 and sum(x*y for x,y in enumerate(u))==F(3,2)
        assert sum((x-F(3,2))**2*y for x,y in enumerate(u))==F(5,4)
        assert sum(abs(x-F(3,2))*y for x,y in enumerate(u))==1
    print("IA",nb,nc,n3,150,3)

def CRT():
    tests=0
    for p in (3,5,7,11,13):
        for k in (1,2,3,4):
            S=0
            for ps in product(range(1,p),repeat=k):
                tests+=1
                S+=sum(all((b*a+2)%p for a in ps) for b in range(p))
            s=1-F(1,(p-1)**2)
            assert F(S,p*(p-1)**k)*F(p,p-1)**k==s**k*(p-1+F(p-1,p-2)**k)/p
    print("CRT",tests)

def U(m,c):
    j=int(1+c*m)
    return m*(2*j-c*m)/(j*(j+1))

def price(z=31,y=1000):
    primes=sieve(y)
    bits=[p for p in range(3,z+1) if primes[p]]
    tail=prod(1+F(1,(p-1)**3) for p in range(z+1,y+1) if primes[p])/(1-F(1,2*(y-1)**2))
    # Use an upper rational with only 12 decimal places for the IA cap.
    tail=(int(tail*10**12)+1)*F(1,10**12)
    var=prob=lower=pay=occ=first=F(0)
    for config in product((0,1),repeat=len(bits)):
        mass=prod(F(1,p) if e else 1-F(1,p) for p,e in zip(bits,config))
        m=2*prod(F(p,p-1) if e else 1-F(1,(p-1)**2) for p,e in zip(bits,config))
        prob+=mass; first+=mass*m; var+=mass*m*m
        t=m-int(m)
        lower+=mass*t*(1-t)
        occ+=mass*U(m,4*tail)
        pay+=mass*m*U(m,4*tail)
    assert first==2 and prob==1 and var==4*prod(1+F(1,(p-1)**3) for p in bits)
    delta=(isqrt(int((tail-1)*var*10**24))+1)*F(1,10**12)
    assert delta**2>=(tail-1)*var
    assert occ>F(21997,100000) and (lower-delta)/2>F(9139,100000) and 1-pay/2+delta/4<F(78236,100000)
    print("partial Euler",len(bits),float(tail),float(var),float(delta))
    print("occupancy >, TV bounds",float(occ),float((lower-delta)/2),float(1-pay/2+delta/4))

def rows(X):
    from collections import Counter
    L=log(X); P=L*log(L)
    prime=sieve(int(4*P*X)+4)
    ps=[p for p in range(int(P)+1,int(2*P)+1) if prime[p]]
    small=[p for p in range(2,int(L)+1) if prime[p]]
    ab=[]; hist={b:Counter() for b in (1,3,5)}
    for q in range(X+1,2*X+1,2):
        a=b=z=0
        for p in ps:
            n=p*q+2
            if prime[n]: a+=log(n); z+=1
            b+=all(n%r for r in small)
        hist[q%6][z]+=1
        ab.append((a,b))
    A=sum(a for a,b in ab); B=sum(b for a,b in ab)
    tv=sum(abs(a/A-b/B) for a,b in ab)/2
    occupied=sum(sum(y.values())-y[0] for y in hist.values())
    print("illustration",X,ps,occupied,len(ab),round(tv,9),{b:sorted(y.items()) for b,y in hist.items()})

if __name__=="__main__":
    IA(); CRT(); price()
    for h in (14,16,18): rows(2**h)
