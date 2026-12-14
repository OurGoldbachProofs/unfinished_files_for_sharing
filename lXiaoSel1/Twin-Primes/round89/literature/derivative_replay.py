"""Independent check of R89a lead derivative trace (4),(5); no network."""
import numpy as np
from itertools import product
from collections import Counter
p=41
m=p-1
r=6
z0=[pow(r,i,p) for i in range(m)]
assert len(set(z0))==m
ph=np.exp(2j*np.pi*np.arange(m)[:,None]*np.arange(m)[None,:]/m)
U=ph/np.sqrt(m)
g=ph@np.exp(2j*np.pi*np.array(z0)/p)/np.sqrt(p)
x=(np.arange(m)[None,:]-np.arange(m)[:,None])%m
ss=(np.arange(m)[None,:]+np.arange(m)[:,None])%m
wh=np.array([1j**((i*i+i)//2)*(1+i%7) for i in range(m)],complex)/13
seen=Counter()
for start in range(0,m,m//8):
    arc=range(start,start+m//8)
    W=ph[:,arc]@wh[arc]
    trace=0
    for h in range(1,m):
        M=W[ss]*g[x]*g[(x+h)%m].conj()/np.sqrt(p)
        R=np.zeros((m,m),complex)
        for a in arc:
            for j,v in enumerate(z0):
                f=(z0[a]*v-1)%p
                if f:R[j,(j+2*a)%m]+=wh[a]*ph[z0.index(f),h]
        assert np.max(abs(M-(m/p)*g[-h]*(U.conj().T@R@U)))<1e-12
        T=R.conj().T@R
        trace+=np.trace(T@T@T)
    words=0
    for f in product(arc,repeat=5):
        a=(f[0]-f[1]+f[2]-f[3]+f[4])%m
        assert (a+m//2)%m not in arc
        if a not in arc:continue
        y=[];phase=1;Z=0
        for j,d in enumerate((*f,a)):
            Znext=(Z+(1 if j%2 else -1)*d)%m
            y.append(z0[(Z+Znext)%m])
            Z=Znext
            phase*=wh[d] if j%2 else wh[d].conjugate()
        assert Z==0
        u,v,w=y[::2];b,c,d=y[1::2]
        assert (u*v*w-b*c*d)%p==0
        lin=(u+v+w-b-c-d)%p
        quad=(u*v+u*w+v*w-b*c-b*d-c*d)%p
        admissible=roots=0
        for t in range(1,p):
            A=(b*t-1)*(c*t-1)*(d*t-1)%p
            B=(u*t-1)*(v*t-1)*(w*t-1)%p
            if A and B:admissible+=1;roots+=(A==B)
        net=m*roots-admissible
        if sorted((u,v,w))==sorted((b,c,d)):
            assert roots==admissible
            seen['diagonal']+=1
        elif set((u,v,w))&set((b,c,d)) or not (lin and quad):
            assert roots<=1
            seen['exception']+=1
        else:
            assert roots==1 and abs(net)<=6
            seen['generic']+=1
        words+=phase*net
    assert abs(words-trace)<1e-8
    print("arc,trace,absolute difference",start,round(trace.real,8),float(abs(words-trace)))
print(seen)
