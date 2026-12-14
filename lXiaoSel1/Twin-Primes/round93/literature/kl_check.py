"""R93d: exact Fourier and path identities (all p-th roots encoded as integer histograms)."""
from itertools import product
from collections import Counter
assert __debug__
def test(p,F,G,J,l):
    V=range(p); U=range(1,p)
    H=lambda x,z: (F(x)-F(z))*(G(x)-G(z))%p
    inv=lambda a: pow(a,-1,p)
    def phase(x,a,b):
        return (a*F(x)+b*G(x)+l*a*b+J(x))%p
    rephase=lambda xi,x: (-xi*(J(x)-F(x)*G(x)*inv(l)))%p
    rays=0
    for i,x,j,z in product(U,V,U,V):
        bins=Counter((-i*phase(x,a,b)+j*phase(z,a,b)-rephase(i,x)+rephase(j,z))%p for a in V for b in V)
        if i==j:
            if F(x)%p==F(z)%p and G(x)%p==G(z)%p:
                assert bins=={0:p*p}
            else:
                assert all(bins[u]==p for u in V)
        else:
            power=(-H(x,z)*inv(l*(inv(i)-inv(j))))%p
            assert all(bins[u]==p-1+p*(u==power) for u in V)
        rays+=1
    for t,x,z in product(V,V,V):
        bins=Counter((-t*h-H(x,z)*inv(l*h))%p for h in U)
        if not t:
            assert bins==({0:p-1} if H(x,z)==0 else {u:1 for u in U})
        else:
            K=Counter((s+t*H(x,z)*inv(l*s))%p for s in U)
            assert K==bins and all(K[u]==K[-u%p] for u in V)
    if p<=5:
        # Product of a sequence of group-algebra matrices versus the uncompressed path phase.
        K={(x,z):Counter((s+H(x,z)*inv(s))%p for s in U) for x,z in product(V,V)}
        x0=1
        b={x:Counter({0:1}) if x==x0 else Counter() for x in V}
        for j in range(4):
            a=b; b={z:Counter() for z in V}
            for x,z in product(V,V):
                for h,v in a[x].items():
                    for k,w in K[x,z].items():
                        b[z][(h+k)%p]+=v*w
        direct=Counter()
        for a in product(V,repeat=3):
            xx=(x0,)+a+(x0,)
            for s in product(U,repeat=4):
                direct[sum(s[j]+H(xx[j],xx[j+1])*inv(s[j]) for j in range(4))%p]+=1
        assert direct==b[x0] and sum(direct.values())==p**3*(p-1)**4
        print('four-step paths',p,sum(direct.values()))
    print('p, gram, kl',p,rays,p**3)
for p in (2,3,5,7):
    test(p,lambda x:x**p,lambda x:(x*x+1)**p,lambda x:x**5+3*x,p-1)
test(11,lambda x:x**3+3,lambda x:x**2+x,lambda x:x**8+5*x,4)
print('PASS')
