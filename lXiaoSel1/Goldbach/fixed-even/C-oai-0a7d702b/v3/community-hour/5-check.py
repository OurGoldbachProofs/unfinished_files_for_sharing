"""Family 5 local checks. Run from v3 with py -3 -B community-hour/5-check.py."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement as cwr
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError('Assertions required')


def interval_max(values):
    n=len(values)
    return max(abs(sum(values[i:j])) for i in range(n+1) for j in range(i,n+1))


def signed_rows():
    n=4
    cnt=0
    for err in product((-1,0,1),repeat=n):
        R=interval_max(err)
        for a,u in product(cwr(range(3),n),repeat=2):
            row=[a[i]*u[n-1-i]*err[i] for i in range(n)]
            assert interval_max(row)<=R*a[-1]*u[-1]
            cnt+=1
    err=[1,-1,1]
    assert interval_max(err)==1 and sum(v*u for v,u in zip(err,(1,0,1)))==2
    print('interval pairs, all subintervals',cnt)
    cnt=active=0
    for w in product((1,2),repeat=n):
        H=sum(z*z for z in w)
        for d in product((-1,0,1,2),repeat=n):
            B=sum(z*y for z,y in zip(w,d))
            for cap in (1,2,8):
                # a/(2*cap) = B/2-H/cap
                a=B*cap-2*H
                for bad in product((0,1),repeat=n):
                    E=sum(bad)
                    good=sum(z<=cap and y>0 and not e for z,y,e in zip(w,d,bad))
                    b=a*a-4*cap*cap*H*(E+good)
                    assert a<=0 or b<=0 or b*b<=64*cap**4*H**2*E*good
                    active+=a>0 and a*a>4*cap*cap*H*E
                    cnt+=1
    print('selection and positive lower counts',cnt,active)


def cyclic():
    # M=4, exact integral real and imaginary parts via pairs.
    powers=[(1,0),(0,1),(-1,0),(0,-1)]
    def norm2(seq,h):
        return sum(sum(v*powers[i*h%4][j] for i,v in enumerate(seq))**2 for j in range(2))
    cnt=fail=0
    for f,g in product(product((-1,0,1),repeat=4),product((0,1),repeat=4)):
        R=max(norm2(f,h) for h in range(4))
        E=sum(v*v for v in g)
        for h in range(4):
            total=0
            for N in range(4):
                row=[f[i]*g[(N-i)%4] for i in range(4)]
                total+=max(norm2(row[i:j],h) for i in range(5) for j in range(i,5))
            # restarting the local phase at i only rotates a complex sum
            assert 16*total<=81*R*E
            fail+=total>R*E
            cnt+=1
    print('cyclic tests, failures if cost omitted',cnt,fail)


def cell_and_rows():
    cnt=block=0
    for a in product((1,2),repeat=3):
        A=sum(a)
        for erase in product((0,1),repeat=3):
            D=sum(x*m for x,m in zip(a,erase))
            if 2*D>A:
                continue
            c=[F(A*(1-m),A-D) for m in erase]
            delta=F(D,A-D)
            change=[x*(v-1) for x,v in zip(a,c)]
            assert sum(change)==0 and sum(map(abs,change))==2*D
            assert interval_max(change)<=D and max(c)<=2
            cnt+=1
            for inside in product((0,1,2),repeat=2):
                coeff=c+list(inside)
                exceptions={i for i,m in enumerate(erase) if m}
                exceptions.update(3+i for i,v in enumerate(inside) if v!=1)
                R=[0]*3
                diff=[F(0)]*3
                deg=[[0]*5 for _ in range(3)]
                for i,j,k in product(range(5),repeat=3):
                    row=(i+j+k)%3
                    val=(i+2*j+k+1)%5
                    R[row]+=val
                    diff[row]+=val*(coeff[i]*coeff[j]*coeff[k]-1)
                    for z in {i,j,k}:
                        deg[row][z]+=val
                isolated=sum(R[i]*deg[i][z] for i in range(3) for z in exceptions)
                cost=((1+delta)**3-1)**2
                assert sum(v*v for v in diff)<=cost*sum(v*v for v in R)+(49-cost)*isolated
                assert sum(v*v for v in diff)<=98*(max(R)*sum(row[z] for row in deg for z in exceptions)
                        +delta**2*sum(v*v for v in R))
                block+=1
    print('cells, triple arrays',cnt,block)


def positive_tail():
    # Upper recurrence for the odd tail k>20, no sign cancellation.
    s,J,Z=400,1000,10**24
    w=factorial(J)
    mass=w
    P=[Z]+[0]*J
    num=0
    for j in range(1,J+1):
        w=w*s//j
        mass+=w
        for k in range(j,0,-1):
            P[k]=((j-1)*P[k]+P[k-1]+j-1)//j
        P[0]=0
        assert sum(P)>=Z
        num+=j*w*sum((k-1)*P[k] for k in range(21,j+1,2))
    cost=F(num,Z*mass)+F(s*J*J*w,(J-s)*mass)
    assert cost<F(1823,10**6)
    assert sum(F(2412,10000)**j/factorial(j) for j in range(8))>F(14,11)
    assert F(401,2**224)<F(1,100000)
    print('odd tail upper, millionths',1+cost.numerator*10**6//cost.denominator)


def weight_check():
    cnt=0
    for f,g,h in product(product((0,1,2),repeat=3),
                         product((0,1,2,3),repeat=3),
                         product((0,1),repeat=3)):
        # c=g/2. Multiply the positive-part inequality by 2.
        delta=[a*(b-2) for a,b in zip(f,g)]
        W=sum(a*r for a,r in zip(delta,h))
        assert abs(W)<=2*sum(f)+abs(sum(delta))
        cnt+=1
    print('one-sided cap tests',cnt)


def rectangle():
    bound=24_000_012
    flags=bytearray([1])*(bound+1)
    flags[0]=flags[1]=0
    for p in range(2,isqrt(bound)+1):
        if flags[p]:
            flags[p*p::p]=bytes((bound-p*p)//p+1)
    # The first two scales have every eligible small prime dividing N.
    for N in (12_000_000,24_000_000,24_000_012):
        x=N//2
        cnt=true=weighted=0
        for p in range(2,10):
            if not flags[p] or not (x**5<p**100<x**10):
                continue
            for q in range(2,100):
                if not flags[q] or not (x**15<q**100<x**23):
                    continue
                for r in range(x//(2*p*q)+1,x//(p*q)+1):
                    if not flags[r] or not (x**133<r**200<x**162):
                        continue
                    n=p*q*r
                    assert x<2*n and n<=x and p<q<r
                    assert sum(v**100<x**44 for v in (p,q,r))==2
                    cnt+=1
                    true+=flags[N-n]
                    # Finite illustration with roughness threshold 3, not exp((log T)^(.75)).
                    weighted+=flags[N-n]*(1-int(p>3))
        print('box',N,cnt,true,weighted)
        assert cnt>0 and weighted==0
        assert (true>0)==(N==bound)
    print('short mean ratios for beta=3/4, exponents',
          F(3,4), F(3,4)*(1+F(3,4))-1)
    assert F(3,4)*(1+F(3,4))-1==F(5,16)
    assert F(291890,1000)/10**6 < F(1,3000)


if __name__=='__main__':
    signed_rows()
    cyclic()
    cell_and_rows()
    positive_tail()
    weight_check()
    rectangle()
