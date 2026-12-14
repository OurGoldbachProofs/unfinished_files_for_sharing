"""R90s. Exact small-field diagnostics; no numerical claim of power saving."""
from itertools import product, permutations, combinations_with_replacement
from collections import Counter
from math import isqrt


def prime(q):
    return q >= 2 and all(q % j for j in range(2, isqrt(q)+1))


def root(q, n):
    for y in range(2, q):
        t = pow(y,(q-1)//n,q)
        if len({pow(t,j,q) for j in range(n)}) == n:
            return t
    raise AssertionError((q,n))


def test(p, trace=False):
    m, G = p-1, range(1,p)
    inv = [0]+[pow(j,-1,p) for j in G]
    quad = [0]+[1 if pow(j,m//2,p)==1 else -1 for j in G]
    nf, nq, ng, nonzero = 0,0,0,0
    a=1
    branches = {}
    for b,y,w,z in permutations(range(2,p),4):
        if b==p-1: continue
        t2=(a+b+w-y-z)%p
        t1=(a*b+a*w+b*w-y*z)%p
        t0=a*b*w%p
        n=inv[(y-z)**2%p]
        P=-(z-a)*(z-b)*(z-w)*n%p
        Q=-(y-a)*(y-b)*(y-w)*n%p
        C=(t2-P-Q)%p
        assert P and Q
        u,v=-2*C%p,(C*C-4*P*Q)%p
        ta=P*(a-y)*inv[(a-z)%p]%p
        tb=P*(b-y)*inv[(b-z)%p]%p
        assert ta and tb and ta!=tb
        assert not (ta*ta+(C-a)*ta+P*Q)%p
        assert not (tb*tb+(C-b)*tb+P*Q)%p
        c=ta*inv[tb]%p
        assert not ((a-y)*(b-z)-c*(b-y)*(a-z))%p
        key=b,u,v,ta,tb,y
        assert key not in branches
        branches[key]=w,z
        nf+=1
        for x in range(p):
            A=x-t2
            B=t1-x*(y+z)
            D=x*y*z-t0
            delta=(B*B-4*A*D)%p
            assert delta*n%p==(x*x+u*x+v)%p
            nq+=1
            if x not in (0,a,y,w,b,z) and A%p and D%p:
                assert sum(1 for t in G if (A*t*t+B*t+D)%p==0)==1+quad[delta]
                ng+=1
    L=[[quad[(x*x+u*x+v)%p] for u,v in product(range(p),repeat=2)] for x in range(p)]
    lines=0
    for a,b,c,d in combinations_with_replacement(G,4):
        if all(y%2==0 for y in Counter((a,b,c,d)).values()): continue
        total=sum(i*j*k*l for i,j,k,l in zip(L[a],L[b],L[c],L[d]))
        assert abs(total)<=2*p+1
        nonzero += bool(total)
        lines+=1
    print('p,root pairs,discriminants,clean roots,4-lines,nonzero:',p,nf,nq,ng,lines,nonzero)
    if not trace: return
    # Reduce the cyclotomic identities at a prime q = 1 mod p(p-1).
    q=p*m+1
    while not prime(q): q+=p*m
    r,s,d=root(q,p),root(q,m),root(p,m)
    ex={pow(d,i,p):i for i in range(m)}
    def ch(i,y):
        return pow(s,ex[y%p]*i%m,q) if y%p else 0
    def gauss(i,sign):
        return sum(pow(r,sign*v%p,q)*ch(sign*i,v) for v in G)%q
    def matmul(A,B):
        return [[sum(x*y for x,y in zip(row,col))%q for col in zip(*B)] for row in A]
    # Nonconstant test with nontrivial zero sets; cyclic weights are NOT absolute.
    u=[(3*i*i+7*i+1)%11 for i in range(m)]
    v=[(5*i*i+3*i+2)%13 for i in range(m)]
    lhs=0
    R=range(m)
    for h in range(1,m):
        T=[]
        for sign in (1,-1):
            D=[]
            g=gauss(-h,sign)
            for i in R:
                z=sum(ch(sign*i,y)*ch(sign*h,y-1) for y in G)%q
                assert z*g%q == gauss(i,sign)*gauss(i+h,-sign)%q
                D.append(z)
            T.append([[u[i]*D[(i-j)%m]*v[j]%q for i in R] for j in R])
        K=matmul(list(zip(*T[1])),T[0])
        J=matmul(K,matmul(K,K))
        lhs+=sum(J[i][i] for i in R)
    def weight(z):
        return [[sum(c*c*ch(-i,y*inv[x]) for i,c in enumerate(z))%q if y and x else 0
                 for y in range(p)] for x in range(p)]
    A,B=weight(v),weight(u)
    rhs=0
    clean=total=0
    x=1
    for a,y,w,z,b in product(G,repeat=5):
        c=A[x][a]*B[a][y]*A[y][w]*B[w][z]*A[z][b]*B[b][x]%q
        count=sum(1 for t in G if 0!=(t-a)*(t-b)*(t-w)%p==(t-x)*(t-y)*(t-z)%p)
        num=len({x,a,y,w,z,b})
        total+=1
        if num==6: clean+=1
        rhs+=c*(m*count-m+num)
    assert lhs%q==rhs%q
    print('q,cycles,distinct,trace mod q:',q,total,clean,lhs%q)


if __name__ == '__main__':
    assert __debug__
    for p in [5,7,11,13,17,19]:
        test(p,p<=13)
