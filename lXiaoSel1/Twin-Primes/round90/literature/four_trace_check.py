"""Check R90b (3)-(7) against full counting and complex matrices, not asymptotics."""
import numpy as np
from itertools import product
for p,primitive in [(13,2),(17,3),(29,2)]:
    m=p-1
    z=np.asarray([pow(primitive,k,p) for k in range(m)],dtype=np.int64)
    ind={int(v):i for i,v in enumerate(z)}
    assert len(ind)==m
    leg=[0]+[1 if pow(k,m//2,p)==1 else -1 for k in range(1,p)]
    I=np.arange(m)
    F=np.exp((2j*np.pi/m)*I[:,None]*I[None,:])
    g=F@np.exp((2j*np.pi/p)*z)/np.sqrt(p)
    u=((3*I*I+5*I+1)%11)/10
    v=((5*I*I+8*I+2)%13)/12
    W=((I*I+7*I+11)%17)/16
    X=(I[None,:]-I[:,None])%m
    lhs=0
    for h in range(1,m):
        M=g[X]*g[(X+h)%m].conj()/np.sqrt(p)
        T=v[:,None]*M*u[None,:]
        U=T.conj().T@T
        lhs+=W[h]*np.trace(U@U).real
    A=F.conj()@(u*u)/m;B=F.conj()@(v*v)/m;C=F@W/m
    rhs=0j
    regular=0; exceptional=0; identical=0
    byfibre={}
    for ix,ia,ic in product(range(m),repeat=3):
        x,a,c=map(int,(z[ix],z[ia],z[ic]))
        coef=A[-ix]*B[ia]*A[ic-ia]*B[ix-ic]
        N=[0]*p;ad=0
        for j in range(1,p):
            R=(j*x-1)*(j*a-1)%p
            S=(j-1)*(j*c-1)%p
            if R and S:
                ad+=1
                N[R*pow(S,-1,p)%p]+=1
        for il in range(m):
            l=int(z[il])
            t=((2*l-1)*a-l*(1+c))%p
            b=((a-l*(1+c))**2+4*l*(1-l)*c)%p
            d=(1-l)*(a-1)%p
            assert b==(t*t+4*d*(d+1+t))%p
            if d:
                assert a==(1+d*pow(1-l,-1,p))%p
                if ix==0:byfibre.setdefault((t,b),set()).add(d)
            if l!=1 and (x*a-l*c)%p and {x,a}.isdisjoint({1,c}):
                assert N[l]==1+leg[(x*x+2*t*x+b)%p]
                regular+=1
            elif l==1 and sorted((x,a))==sorted((1,c)):
                assert N[l]==ad
                identical+=1
            else:
                assert N[l]<=2
                exceptional+=1
            rhs+=coef*C[il]*(m*N[l]-ad)
    rhs*=(m/p)**4
    assert abs(rhs-lhs)<1e-8
    assert max(map(len,byfibre.values()))<=2
    print(p,round(lhs,9),abs(lhs-rhs),'regular,exception,identity',regular,exceptional,identical)
    # Exhaustive fourth moment fibres for p=13, using all nonzero x.
    if p==13:
        H=np.array([[leg[(x*x+2*t*x+b)%p] for t in range(p) for b in range(p)] for x in range(1,p)])
        W4=(H[:,None,:]*H[None,:,:]).reshape(m*m,-1)
        T=W4@W4.T;largest=0
        for i,j,k,l in product(range(m),repeat=4):
            if any([i,j,k,l].count(x)%2 for x in (i,j,k,l)):
                largest=max(largest,abs(T[i*m+j,k*m+l]))
        assert largest<=2*p+1
        print('nonpaired four-line max',largest)
