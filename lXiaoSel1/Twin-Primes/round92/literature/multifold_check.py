"""R92a. Exact reductions mod a splitting prime, not estimates over C."""
from math import isqrt
from itertools import product
from collections import Counter

def prime(q):
    return q>1 and all(q%d for d in range(2,isqrt(q)+1))
def primitive(q):
    # q prime
    return next(g for g in range(2,q) if all(pow(g,(q-1)//d,q)!=1
           for d in range(2,q) if (q-1)%d==0 and prime(d)))
p=31
m=p-1
q=next(t for t in range(p*m+1,200000,p*m) if prime(t))
z=primitive(q)
omega=pow(z,(q-1)//p,q)
chi=pow(z,(q-1)//m,q)
xi=primitive(p)
X=[pow(xi,j,p) for j in range(m)]
def char(t):return pow(chi,t%m,q)
def add(t):return pow(omega,t%p,q)
def inv(t):return pow(t,-1,q)

def both(hs,sgn):
    # Work without sqrt p in Gauss sums. Conjugation in C is reduced
    # separately by inverting BOTH cyclotomic generators before reduction.
    signs=[(sum(h*x for h,x in zip(hs,r))%m,sgn*(-1)**sum(r))
                            for r in product([0,1],repeat=len(hs))]
    assert len(set(x for x,_ in signs))==len(signs)
    g={s:[sum(add(s*a)*char(s*i*j) for j,a in enumerate(X))%q
                    for i in range(m)] for s in [1,-1]}
    P=[1]*m
    # Independent signed product-constrained sum in (2) by discrete-log convolution.
    # Sign for the product index stays fixed under conjugation.
    hyp=[1]+[0]*(m-1)
    for a,b in signs:
        P=[v*g[b][(x+a)%m]%q for x,v in enumerate(P)]
        K=[0]*m
        for i,x in enumerate(X):K[(b*sgn*i)%m]=add(b*x)*char(b*a*i)%q
        hyp=[sum(v*K[j-i] for i,v in enumerate(hyp))%q for j in range(m)]
    # hyp is the unsigned sum; Katz's trace sign is minus.
    M=[sum(v*char(-sgn*j*x) for x,v in enumerate(P))*inv(m)%q for j in range(m)]
    assert M==hyp
    return P,M

def compare(hs,I,J,coset=False):
    P,M=both(hs,1);Pb,Mb=both(hs,-1)
    U=[sum(char(-x*i) for i in I)*sum(char(x*i) for i in I)%q for x in range(m)]
    V=[sum(char(-x*i) for i in J)*sum(char(x*i) for i in J)%q for x in range(m)]
    rhs=exc=0
    for u,v in product(range(m),repeat=2):
        if 1 not in Counter([0,u,v,(u+v)%m]).values():
            exc+=1
            assert u==0 or v==0 or u==v==m//2
        B=sum(M[z]*Mb[(z+u)%m]*M[(z+u+v)%m]*Mb[(z+v)%m] for z in range(m))
        rhs+=U[u]*V[v]*B
    assert exc==2*m
    lhs=0
    for a in range(m):
        t=0
        for i,j in product(I,repeat=2):
            t+=sum(P[(i-b+a)%m]*Pb[(j-b+a)%m] for b in J)*sum(
                    Pb[(i-b+a)%m]*P[(j-b+a)%m] for b in J)
        if coset:
            K=I
            assert I==J
            u2=sum(P[(a+x)%m]*Pb[(a+x+h)%m]*Pb[(a+x+k)%m]*P[(a+x+h+k)%m]
                       for x,h,k in product(K,repeat=3))
            assert (t-len(K)*u2)%q==0
        lhs+=t
    assert lhs*inv(m)%q==rhs%q
    print('p,q,derivatives,I,J,avgTraceResidue,non-singletons:',
          p,q,hs,len(I),len(J),rhs%q,exc)
for hs in [(1,2),(1,2,4),(1,2,4,8)]:
    compare(hs,[0,1,2,9,17,29],[1,3,8,20,23])
    K=list(range(0,m,5))
    compare(hs,K,K,True)

