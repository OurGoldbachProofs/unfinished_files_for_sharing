"""R96e: exact finite root bookkeeping and a toy support check, not asymptotics."""
from fractions import Fraction as Q
from math import gcd, prod, isqrt
from decimal import Decimal as D, localcontext
from hashlib import sha256

def wheel():
    small=(2,3,5,7,11,13)
    M=prod(small)
    V=lambda n:prod(Q(p-1,p) for p in small if p<=n)
    W=lambda n:prod(Q(p-2,p-1) for p in small if 2<p<=n)
    C=(V(7)-V(13))*(1-W(7)/W(5))
    R=W(7)-W(13)
    K=lambda t:gcd(t,210)==1 and gcd(t,M)>1
    p=31
    units=[i for i in range(M) if gcd(i,M)==1]
    U=len(units)
    num=0
    for d in (6,30):
        wd=prod(Q(l-2,l-1) for l in small if l>2 and d%l==0)
        phi=sum(gcd(i,d)==1 for i in range(d))
        for a in range(d):
            if gcd(a,d)>1:continue
            h=2 if a%3==1 else -2
            live=int(gcd(a-h,d)==1)
            f=[k for k in range(a,M,d) if K(k) and (k-h)%7==0]
            fj=[k for k in f if gcd(k-h,30)==1]
            target=[q for q in units if (p*q+h)%d==a and K(p*q+h)]
            assert Q(len(f),M)==C/phi
            assert Q(len(fj),M)==live*C*W(5)/(phi*wd)
            assert Q(len(target),U)==live*R/(phi*wd)
            base=Q(1,101);tau=Q(1,101**2)
            value=Q(len(f),M)*base/C-Q(len(fj),M)*tau/(W(5)*C)
            value+=Q(len(target),U)*tau/R
            assert value==base/phi
            num+=1
    print("CRT",M,num,C,R)
    
def toy():
    # Finite cutoffs Y=3, upper endpoint 29: target rows only. No filler quota asserted.
    X=2**24; hi=2*X+4
    P=bytearray(b'\x01')*(hi+1);P[:2]=b'\0\0'
    for t in range(2,isqrt(hi)+1):
        if P[t]:
            P[t*t::t]=bytes((hi-t*t)//t+1)
    primes=[p for p in range(2,isqrt(X)+1) if P[p] and p**500>X**103 and p**4<=X]
    assert min(primes)>29
    with localcontext() as ctx:
        ctx.prec=60
        # Finite rational proxy, not an evaluation of the infinite product.
        L=D(X).ln();H=D('1.3203236')*X/L**2
        totals=[0,0]
        samples=[set(),set()]
        for i,p in enumerate(primes):
            v=D(p).ln()/L
            scale=H/(p-1)/(1-v)
            qs=[q for q in range(X//p+1,2*X//p+1) if P[q]]
            for h in (-2,2):
                K=[p*q+h for q in qs if X+3<p*q+h<2*X-3
                   and gcd(p*q+h,6)==1 and gcd(p*q+h,5*11*13*17*19*23*29)>1]
                c=[int(scale),int((2-2*(i%2))*scale)]
                assert max(c)<=len(K),(p,h,c,len(K))
                for j in (0,1):
                    samples[j].update(K[:c[j]])
                    totals[j]+=c[j]
                print("row",p,h,len(qs),sum(P[p*q+h] for q in qs),len(K),*c)
        for j,A in enumerate(samples):
            assert len(A)==totals[j] and all(not P[k] and not P[k-2] and not P[k+2] and k-2 not in A and k+2 not in A for k in A)
            for i,p in enumerate(primes):
                for h in (-2,2):
                    assert sum((k-h)%p==0 and P[(k-h)//p] for k in A)==int((1 if j==0 else 2-2*(i%2))*H/(p-1)/(1-D(p).ln()/L))
            print("table",j,len(A),sha256(b''.join(k.to_bytes(4,'little') for k in sorted(A))).hexdigest())

if __name__=='__main__':
    wheel()
    toy()

