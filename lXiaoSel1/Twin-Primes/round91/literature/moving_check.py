"""R91a small-table tests: operator translation, SVD pairing, Parseval. No asymptotic claim."""
import numpy as np
from itertools import product
p=61
m=p-1
gen=2
F=np.arange(m)
z=np.asarray([pow(gen,j,p) for j in F.tolist()])
assert len(set(z))==m
W=np.exp(2j*np.pi*F[:,None]*F[None,:]/m)
g=W@np.exp(2j*np.pi*z/p)/np.sqrt(p)
x=(F[None,:]-F[:,None])%m
s=(2*F[None,:]+F[:,None])%m
t=(F[None,:]+3*F[:,None])%m
u=(3*F[None,:]-2*F[:,None])%m
S=[1,3,9,12,15,23,39,49,54]
T=[2,8,16,18,19,21,27,29,35,37,47,52]
V=[1,2,3,9,10,12,17,23,41,50]
C=np.isin(s,S)
D=np.sqrt(p)/m*g[x]
lifts={}
for i,j in product(F,F):
    if s[j,i]==0:lifts.setdefault(int(t[j,i]),(int(i),int(j)))
assert len(lifts)==12
prng=np.random.default_rng(31415926)
weights=np.exp(2j*np.pi*prng.random((m,m)))
byclass=[]
for base in range(5):
    t0=(t+base)%m
    edges=C*np.isin(t0,T)*weights[s,t0]
    rhos=[];a=[];b=[];norms=[]
    for delta,(I,J) in lifts.items():
        rho=(J-I)%m
        t1=(t+base+delta)%m
        actual=D*C*np.isin(t1,T)*weights[s,t1]
        test=np.sqrt(p)/m*g[(x+rho)%m]*edges
        assert np.max(abs(np.roll(actual,(J,I),axis=(0,1))-test))<1e-12
        L,sing,R=np.linalg.svd(test)
        norms.append(sing[0]);a.append(R[0].conj());b.append(L[:,0])
        rhos.append(rho)
    assert max(rhos.count(r) for r in rhos)<=3
    H=sum(g[(x+r)%m]*aa[None,:]*bb[:,None].conj() for r,aa,bb in zip(rhos,a,b))/len(rhos)
    assert abs(np.sqrt(p)/m*np.sum(H*edges)-np.mean(norms))<1e-12
    I=np.where((F%4)<=1)[0]
    J=np.where((F%5)>=1)[0]
    mass=(abs(H[np.ix_(J,I)])**2).sum()
    re=0
    for n,r in enumerate(rhos):
        for l,z0 in enumerate(rhos):
            M=g[(x+r)%m]*g[(x+z0)%m].conj()/np.sqrt(p)
            A=(a[n]*a[l].conj())[I]
            B=(b[n]*b[l].conj())[J]
            re+=np.sqrt(p)*np.vdot(B,M[np.ix_(J,I)]@A)
    assert abs(mass-re/len(rhos)**2)<1e-12
    byclass.append([np.count_nonzero(edges),float(min(norms)),float(max(norms)),float(mass)])
print("5 classes,12 shifts each; edges, extreme norms, rectangle pairing")
for z1 in byclass:print(*(round(x,8) for x in z1))
# Exact finite-frequency Parseval, two independent offset coordinates
v1=np.isin(F,T)
v2=np.isin(F,V)
a=prng.normal(size=m)+1j*prng.normal(size=m);a/=np.linalg.norm(a)
b=prng.normal(size=m)+1j*prng.normal(size=m);b/=np.linalg.norm(b)
M=D*a[None,:]*b[:,None].conj()
V1,V2=np.fft.fft(v1)/m,np.fft.fft(v2)/m
tot=rhs=0.
for label in S:
    i,j=np.nonzero(s==label)
    L1=v1[(t[i,j]+F[:,None])%m]
    L2=v2[(u[i,j]+F[:,None])%m]
    Z=(L1*M[i,j])@L2.T
    R=((W[:,t[i,j]]*M[i,j])@W[:,u[i,j]].T)*V1[:,None]*V2[None,:]
    assert np.max(abs(Z-W@R@W.T))<1e-12
    tot+=(abs(Z)**2).sum()
    rhs+=m*m*(abs(R)**2).sum()
assert abs(tot-rhs)<1e-12
print("two-offset Parseval",tot,rhs)
