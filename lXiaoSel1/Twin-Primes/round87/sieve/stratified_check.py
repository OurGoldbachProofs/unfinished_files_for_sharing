"""R87s: small, double-precision consistency checks on the proposed rule.
Only NumPy and Python stdlib. These are synthetic vectors, not prime data.
"""
from itertools import product, permutations
from math import pi, sqrt
import numpy as np

tol = 5e-9

def finite(p,a):
    q=p**a
    M=q-q//p
    D=(p-1)*p**(a//2)
    l=M//D
    g=next(i for i in range(2,q) if i%p and
           len({pow(i,j,q) for j in range(M)})==M)
    U=np.array([pow(g,j,q) for j in range(M)])
    # J is the subgroup of size D. Restricted character indices are i mod D.
    J=U[::l]
    assert len(J)==D and np.all([pow(int(x),p-1,p**((a+1)//2))==1 for x in J])
    A=np.exp(2j*pi*U/q)*np.isin(U%p,[1,p-1])/sqrt(2*q//p)
    C=A.conj()
    ac,cc=(np.fft.fft(x)/sqrt(M) for x in (A,C))
    i,j=np.indices((M,M))
    keep=(i%p!=0)&(j%p!=0)&((i-j)%p!=0)&((i-j)%2==0)
    G=np.fft.ifft(np.cos(4*pi*U/q))
    W=keep*ac[:,None]*cc[None,:].conj()*G[(i-j)%M]
    H=np.zeros(D,dtype=complex)
    np.add.at(H,(i+j)%D,W)
    assert np.max(abs(H.imag))<tol and abs(H.sum()-.5)<tol
    assert np.max(abs(D*np.fft.ifft(H)-.5*np.isin(J%p,[1,p-1])))<tol
    assert abs(np.var(D*H.real)-(p**(a//2)/2-.25))<tol
    vf=0.
    for eta in range(D):
        mean=0.
        var=0.
        allvals=[]
        for alpha in range(D):
            B=W[alpha::D,((eta-alpha)%D)::D]
            mean+=M*B.sum()/l
            if l>1:
                F=B-B.mean(axis=0)-B.mean(axis=1)[:,None]+B.mean()
                var+=M*M*np.vdot(F,F).real/(l-1)
            if q==27:
                allvals.append([M*B[np.arange(l),:][:,s].trace() for s in permutations(range(l))])
        assert abs(mean-D*H[eta])<tol
        if allvals:
            outcomes=np.fromiter((sum(x) for x in product(*allvals)),complex)
            assert len(outcomes)==6**6
            assert abs(outcomes.mean()-mean)<tol and abs(outcomes.var()-var)<tol
        vf+=var/D
    if l>1:
        assert vf<=M**2/(D*(l-1))*np.vdot(W,W).real+tol
    else:
        assert vf==0
    print('q,D,l =',q,D,l, 'variance of real conditional mean',round(np.var(D*H.real),9),
          'mean complex inner variance',round(vf,9))

def far(p,a,k,r):
    # On (v,rv) the truncated kernel is square on U. Check both products
    # entrywise, for distinct Teichmueller choices.
    q=p**a
    U=np.array([v for v in range(1,q) if v%p])
    roots=[v for v in range(1,q) if pow(v,p-1,q)==1]
    N=np.arange(1,q,p**((a+1)//2))
    assert len(roots)==p-1 and k%len(N) and r%p not in (0,1)
    mats=[]
    loc=np.full(q,-1)
    loc[U]=np.arange(len(U))
    diff=(1-r)*U
    for z in roots:
        H=np.zeros((len(U),len(U)),dtype=complex)
        for n in N:
            c=z*n%q
            H[np.arange(len(U)),loc[(U*c*c)%q]]+=np.exp(-2j*pi*((k*diff*c)%q)/q)/len(N)
        for K in mats:
            assert np.linalg.norm(H@K.conj().T)<tol
            assert np.linalg.norm(H.conj().T@K)<tol
        mats.append(H)
    print('far orthogonal products',p,a,k,r,len(mats)*(len(mats)-1))

if __name__=='__main__':
    assert __debug__
    for p,a in [(3,2),(3,3),(3,4),(3,5),(3,6),(5,2),(5,3),(5,4),(7,3),(11,2)]:
        finite(p,a)
    for p,a,k,r in [(3,3,1,2),(3,4,3,2),(3,5,1,5),(5,3,1,3),(5,4,5,2)]:
        far(p,a,k,r)
