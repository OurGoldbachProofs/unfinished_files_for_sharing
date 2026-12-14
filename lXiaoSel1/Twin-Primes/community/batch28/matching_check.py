"""Finite checks only, complex128, NumPy FFT; not a large-X experiment."""
import numpy as np
from math import pi, sqrt, gcd, prod

def test(p,a):
    q=p**a
    M=q-q//p
    g=next(i for i in range(2,q) if i%p and
           len({pow(i,j,q) for j in range(M)})==M)
    U=np.array([pow(g,j,q) for j in range(M)])
    A=np.exp(2j*pi*U/q)*np.isin(U%p,[1,p-1])/sqrt(2*q//p)
    C=A.conj()
    assert abs(np.vdot(A,A)-1)<1e-10
    ac=np.fft.fft(A)/sqrt(M)
    cc=np.fft.fft(C)/sqrt(M)
    assert np.max(abs(ac[::p]))<1e-11 and np.max(abs(cc[::p]))<1e-11
    i,j=np.indices((M,M))
    keep=(i%p!=0)&(j%p!=0)&((i-j)%p!=0)&((i-j)%2==0)
    D=np.zeros((M,M),complex)
    np.add.at(D,((i+j)%M,(i-j)%M),keep*ac[:,None]*cc[None,:].conj())
    Z=np.zeros((M,q),complex)
    Z[:,U]=np.fft.ifft(D,axis=1)
    S=np.fft.fft(Z,axis=1)
    assert np.max(abs(S[:,0]))<1e-10
    assert np.max(abs(Z-Z[:,(-np.arange(q))%q]))<1e-10
    H=.5*(S[:,2]+S[:,-2])
    assert np.max(abs(H.imag))<1e-10
    Apsi=np.cumsum(Z.real,axis=1)
    left=np.mean(Apsi**2,axis=1)
    assert np.max(abs(Apsi[:,-1]))<1e-10
    assert np.max(abs(np.mean(Apsi,axis=1)))<1e-10
    # independent inversion for the squared integral
    freq=np.arange(1,q)
    denom=np.abs(1-np.exp(-2j*pi*freq/q))**2
    right=np.sum(np.abs(np.fft.fft(Z.real,axis=1)[:,1:])**2/denom,axis=1)/q**2
    assert np.max(abs(left-right))<1e-10
    assert np.min(8*pi*pi*left-H.real**2)>-1e-10
    z=U
    pos=(z%p==1); neg=(z%p==p-1)
    value=np.zeros(M)
    for sign,mask in [(1,pos),(-1,neg)]:
        value[mask]=.5*np.cos(2*pi*((z[mask]-sign)**2%q)/q)
    assert np.max(abs(value-np.fft.ifft(H)*M))<1e-10
    assert np.max(abs(value-value[(-np.arange(M))%M]))<1e-10
    assert abs(H.sum()-.5)<1e-10
    if a==2:
        price=1/(2*(p-1))
    else:
        price=sum(np.cos(2*pi*np.arange(p)**2/p)**2)/(2*p*(p-1))
    assert abs(np.dot(H.real,H.real)-price)<1e-10
    assert abs(np.var(M*H.real)-(M*price-.25))<1e-10
    # supersum envelope: centered nonzero Fourier frequencies
    upper=np.sum(np.linalg.norm(S[:,1:],axis=0)/(2*np.minimum(freq,q-freq)))
    assert np.linalg.norm(np.max(abs(np.cumsum(Z,axis=1)),axis=1))<=upper+1e-10
    print((p,a),M,'offsets',int(keep.sum()),'edges','cos-var',round(M*price-.25,9))
    return q,Apsi

def combined(r,s):
    q,F=r
    t,G=s
    grid=np.union1d(np.arange(q)*t,np.arange(t)*q)
    w=np.diff(np.append(grid,q*t))/(q*t)
    M,N=len(F),len(G)
    laws=np.r_[np.full(M,1/(3*M)),np.full(N,2/(3*N))]
    Y=np.vstack([3*M*F[:,grid//t],1.5*N*G[:,grid//q]])
    A=F[:,grid//t].sum(axis=0)+G[:,grid//q].sum(axis=0)
    assert np.max(abs(A-laws@Y))<1e-10
    paired=laws@((Y*w)@Y.T)@laws
    true=np.dot(A*A,w)
    separate=np.dot(F[:,grid//t].sum(axis=0)**2+G[:,grid//q].sum(axis=0)**2,w)
    naive=laws@(Y**2@w)
    assert abs(paired-true)<1e-10 and naive>true and abs(true-separate)>1e-6
    print('two rows; true, paired, separate, naive',*(round(x,9) for x in (true,paired,separate,naive)))

if __name__=="__main__":
    rows=[test(p,a) for a in (2,3) for p in ((3,5,7,11,13,17,19) if a==2 else (3,5,7))]
    combined(rows[0],rows[1])
