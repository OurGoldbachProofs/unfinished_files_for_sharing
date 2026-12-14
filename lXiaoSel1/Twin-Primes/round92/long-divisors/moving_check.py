"""LD20 rational coefficient checks; not an asymptotic verification."""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
from itertools import product

def checkpoly(M=12):
    ps = [[F(1)]]
    for m in range(1,M+1):
        v = [F(0)]*(m+1)
        for j in range(1,m+1):
            for i,u in enumerate(ps[m-j]):
                v[i] += u/m
                v[i+1] -= F(j,j+1)*u/m
        ps.append(v)
    assert ps[1]==[1,F(-1,2)]
    assert ps[2]==[1,F(-5,6),F(1,8)]
    # Expand exp(-kx) sum_a x^a P_a(kx), compare (1-x)^(k-1)
    count=0
    for k in [F(j,4) for j in range(4,61)]:
        aim=1
        for m in range(0,M+1):
            got=sum(p*k**i*(-k)**(m-a-i)/factorial(m-a-i)
                    for a in range(m+1) for i,p in enumerate(ps[a]) if a+i<=m)
            assert got==aim
            aim*=F(m+1-k,m+1)
            count+=1
    print('Taylor through order',M,'cases',count)

def eu():
    ct=0
    for p in (2,3,5,7,11,13,17,29):
        sig = 1 if p==2 else -1
        def g(a,b):
            if min(a,b)<0:return F(0)
            if a==b==0:return F(1)
            if min(a,b)==0:return F(0)
            return F(sig,p**(a+b))
        for a,b in product(range(10),repeat=2):
            v=sum(F((-1)**(i+j),p**(i+j))*g(a-i,b-j)
                  for i,j in product(range(2),repeat=2))
            if min(a,b)>0 and p>2 or max(a,b)>1:
                assert v==0
            else:assert v==F((-1)**(a+b),p**max(a,b))
            ct+=1
        for u,v in product((F(1),F(4,3),F(5,2),F(4),F(20)),repeat=2):
            a,b=p*u-1,p*v-1
            if p>2:assert (a+1)/(a*(a*b-1))<=1/(u*v*(p-1)*(p-2))
            else:assert (a+1)/(a*(a*b+1))>=1/(a*b)
    assert F(861,1000)-F(81,100)*F(69,100)<F(31,100)<F(1,3)
    print('Euler coefficients',ct)

def checkcrt():
    # Artificial dyad of exact full periods, including even and repeated factors.
    labels=[2,3,5,7]
    data=[(1,1,0)]
    for p in labels:data += [(p*d,-u,v+p.bit_length()) for d,u,v in data]
    w=1
    for p in labels:w*=p
    dR,eR=10,14
    ct=0
    for h in (-2,2):
        for k,j in product(range(1,10),repeat=2):
            direct = sum(
                sum(u*max(dR-v,0)**k for d,u,v in data if n%d==0)
                *sum(u*max(eR-v,0)**j for e,u,v in data if (n+h)%e==0)
                for n in range(w,2*w))
            model = sum((w//lcm(d,e))*u*t*max(dR-v,0)**k*max(eR-y,0)**j
                        for d,u,v in data for e,t,y in data if h%gcd(d,e)==0)
            assert direct==model
            ct+=1
    print('mixed CRT',ct,'period',w)

if __name__=='__main__':
    assert __debug__
    checkpoly()
    eu()
    checkcrt()
