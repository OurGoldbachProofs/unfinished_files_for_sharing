"""Directed arithmetic for the true ZZ and ZZ+PF/2 lower estimates.
External analytical inputs are listed in zz-floor.md, not sampled here."""
from fractions import Fraction as f
assert __debug__
def bounds(x):
    t=(x-1)/(x+1)
    assert 0<=t<=f(3,5)
    a=2*sum(t**k/k for k in range(1,62,2))
    return a,a+2*t**63/(63*(1-t*t))
def check_buchstab(K=500):
    unit=10**13
    w=[]
    for i in range(K+1):
        t=f(K+i,K)
        w.append((1+bounds(t)[0])*unit//(1+t))
    m=((1+bounds(f(2))[0])*unit//1)*K
    values=[f(m,3*K*unit)]
    for i in range(K):
        m+=min(w[i],w[i+1])
        values.append(f(m,(3*K+i+1)*unit))
    print('Buchstab, min mesh lower',float(min(values)))
    assert min(values)>f('.5608')
check_buchstab()
a,b=f('.144'),f('.272')
G,q,e,e0,c,f0=map(f,('3.049255','.019955259905','.06404624','.064041','1.72318','.10639'))
w=f('.00108835149')
d=f('.22762')*f('.5608')/f('.55')
z=c+d
T=f(10,3)*bounds((f('.6')-a)/a)[0]
M=4*bounds((1-a)/(3*a))[1]+2*bounds(3*b/(2-5*b))[1]
k=T-M/2
assert f('2.23162')<k<G
raw=G*(2*z-G-2*e)
zz=raw-q+w*e0
joint=raw+2*k*e-f(20,3)*(e-f0/2)+w*e0
print('d,z,T,M,k',*[float(t) for t in (d,z,T,M,k)])
print('ZZ, ZZ+PF/2, EL2',*[float(t) for t in (zz,joint,w*e0)])
assert zz>f('2.21580') and joint>f('2.44927') and e0*w>f('.00006969')

