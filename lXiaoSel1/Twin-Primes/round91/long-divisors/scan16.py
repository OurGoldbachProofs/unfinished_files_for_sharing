"""exploration: no rigorous bound; fixed seed."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, math,sys
rng=np.random.default_rng(132000002)
M=9
C=np.arange(2,M+1)
def gen(k,N=10000):
    alpha=min(.7,3.5/k)
    x=rng.dirichlet([alpha]*k,size=N)
    w=np.exp(k*math.lgamma(alpha)-math.lgamma(k*alpha)-math.lgamma(k+1)-np.log(x).sum(axis=1)*alpha)/N
    X=np.zeros((N,len(C)))
    for start in range(0,N,250):
        t=x[start:start+250]
        A=np.ones((len(t),1)); S=np.ones(1)
        for v in t.T:
            S=np.r_[S,-S]
            A=np.c_[A,A-2*v[:,None]]
        np.maximum(A,0,A)
        D=A.copy()
        for j,m in enumerate(C):
            D*=A
            if k>m and (k-m)%2==0:continue
            X[start:start+len(t),j]=D@S
    return X*w[:,None]
X=[gen(k,50000 if k<7 else 12000 if k<9 else 5000) for k in range(3,12)]
D=np.concatenate(X)
K=3.24331
def score(a):
    return 2*(C@a)-K*np.maximum(D@a,0).sum()
def analyze(a):
    print('score',score(a),'a',a,'s',2*C@a, 'I2',end=' ')
    x=np.linspace(0,1,10001)
    w=1-x[:,None]**C@a
    print(np.trapezoid(2*w[:-1]/(1-x[:-1]**2),x[:-1]),'w',w[::1000])
    for j,V in enumerate(X):
        G=V@a
        print(j+3,*[round(n,5) for n in [G.sum(),sum(np.maximum(G,0)),sum(np.minimum(G,0))]])
a=np.zeros(len(C));a[0]=2;a[1]=-1
for V in X:print(np.round(V.sum(axis=0),3))
analyze(a)
def opt(k,b=None):
    G=D[:,:k]
    if b is None:b=a[:k].copy()
    X0=(G@b)
    for it in range(80):
        diff=np.diff(2*C[:k])
        v=G.T@(X0>0)
        grad=2*(C[:k]-1).astype(float)-K*v
        grad-=np.mean(grad)
        if np.linalg.norm(grad)<1e-5:break
        grad=grad/np.linalg.norm(grad)
        x=G@grad
        lo=-.01; hi=.5
        z=2*C[:k]@grad
        for _ in range(20):
            c=(lo+hi)/2
            if z>K*x@(X0+c*x>0):lo=c
            else:hi=c
        b+=grad*lo
        X0+=x*lo
    analyze(np.pad(b,(0,len(C)-k)))
for i in [2,3,4,5,6,8]:opt(i)
