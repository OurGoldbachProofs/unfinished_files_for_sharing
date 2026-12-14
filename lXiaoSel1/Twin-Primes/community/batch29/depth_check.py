"""Finite exact diagnostics for depth.md, not an estimate for a prime family."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F
from math import comb

def exceptional(m):
    left, right = Counter(), Counter()
    for a,b,c,u,v in product(range(m),repeat=5):
        s,t=(a,b,c),(u,v,(a+b+c-u-v)%m)
        def offsets(s,t):
            d=x=0
            A=[]; B=[]
            for si,ti in zip(s,t):
                x=(2*d-si)%m
                A.append(x); B.append((x+ti-si)%m)
                d+=ti-si
            assert d%m ==0
            return A,B
        A,B=offsets(s,t)
        if sorted(A)!=sorted(B): continue
        A1,B1=offsets(t[::-1],s[::-1])
        assert (A1,B1)==(B[::-1],A[::-1])
        left[s]+=1; right[t]+=1
    assert max(left.values())<=8 and max(right.values())<=8
    return m,m**5,sum(left.values()),max(left.values()),max(right.values())

def conv(a,b):
    m=len(a)
    return [sum(a[j]*b[(k-j)%m] for j in range(m)) for k in range(m)]
def grad(a):
    # J times p^(5/2) and its derivative live in Q + sqrt(p)*Q.
    m=len(a)
    b=conv(conv(a,a),a)
    c=conv(conv(b,[a[-j] for j in range(m)]),[a[-j] for j in range(m)])
    r=sum(s*s for s in a)
    return (sum(s*s for s in b),r**3),[(6*z,6*r*r*x) for x,z in zip(a,c)]

def gradientcheck():
    # At order 6 the derivative at zero is sum_{j>=1}(-1)^(j+1) C(6,j) f(j)/j - H_6 f(0).
    cnt=0
    for m in (2,4,6,10):
        for phase in range(5):
            a=[(k*k+phase*k+1)%5 for k in range(m)]
            dual=grad(a)[1]
            v=[(7*k+3*phase)%11-4 for k in range(m)]
            data=[grad([x+j*y for x,y in zip(a,v)])[0] for j in range(7)]
            for k in range(2):
                derivative=sum(F((-1)**(j+1)*comb(6,j),j)*(data[j][k]-data[0][k]) for j in range(1,7))
                assert derivative==sum(x*u[k] for x,u in zip(v,dual));cnt+=1
    # One failing site w_i=3/5 for i=1,2,3; all others have w_i=2/5.
    # The common denominator 125 in a=e_base and factor 1/25 in directions drop out.
    m=10
    a=[27]+[8]*(m-1)
    slope=[-3]+[2]*(m-1)
    g=grad(a)[1]
    h=[sum(s*x[j] for x,s in zip(g,slope)) for j in range(2)]
    assert min(h)>0
    return cnt,h
def price():
    cnt=0
    for w in product([F(k,4) for k in range(5)],repeat=4):
        W=sum(w)
        pair=sum(x*y for x,y in combinations(w,2))
        acts=[]
        for bits in product(range(2),repeat=len(w)):
            prob=F(1)
            for i,h in enumerate(bits):prob*=w[i] if h else 1-w[i]
            if sum(bits):acts.append((bits,prob))
        union=sum(b for _,b in acts)
        for i in range(len(w)):
            assert sum(b*A[i]*(2-sum(A)) for A,b in acts)==w[i]*(1-W+w[i])
        for i,j in combinations(range(len(w)),2):
            assert sum(b*A[i]*A[j] for A,b in acts)==w[i]*w[j]
        for t in range(1,len(w)):
            lhs=sum(b*(sum(A)-t)*(sum(A)-t-1)/(t*(t+1)) for A,b in acts)
            assert lhs==union-2*W/(t+1)+2*pair/(t*(t+1))
            cnt+=1
    for n in range(2,31):
        for j in range(-120,121):
            beta=F(j,100)
            alpha=max(-F(1,k)-(k-1)*beta for k in range(1,n+1))
            b=max(F(1,(n-1)*n),min(F(1,2),beta))
            a=max(-F(1,k)-(k-1)*b for k in range(1,n+1))
            assert all(0<=1+k*a+k*(k-1)*b<=1+k*alpha+k*(k-1)*beta for k in range(1,n+1))
            cnt+=1
    E=lambda k,i:F((k-1)*(k-2),2)+(2-k)*i
    assert E(1,0)==E(3,1)==0
    assert all(E(sum(bits),bits[1])>=0 for bits in product(range(2), repeat=3))
    return cnt
if __name__=='__main__':
    print("exceptional: m full accepted leftdegree rightdegree")
    for m in (2,4,6,10,12): print(*exceptional(m))
    print("derivatives and compensation:",gradientcheck())
    print("depth laws and slope certificates:",price())
