"""Directed rational constants for the shared-factor transfer; no packages."""
from fractions import Fraction as F
def logbounds(x):
    z=(x-1)/(x+1)
    assert 0<=z<1
    p=2*sum(z**(2*j+1)/(2*j+1) for j in range(28))
    return p,p+2*z**57/(57*(1-z*z))
a=F('.265')
def omega(u):
    return (1-u)*logbounds((1-u-a)/a)[0]
T=F('.87048')
cut=list(map(F,['.450','.455','.460','.465','.468']))
w=list(map(F,['.030','.023','.015','.0075','.003',0]))
mass=F(0)
for t,u,v in zip(cut,w,w[1:]):
    b=4*logbounds((1-t)/t)[1]
    assert u<F('.78')*omega(t)
    mass+=(u-v)*(1-b/T)
    print(float(t),'w',float(u),'tail',float(b),'cumulative lower',float(mass))
assert 3*w[0]/omega(F('.40'))<1
assert F('.78')+2*w[0]/omega(F('.335'))<1
assert T-F('.320021')-F('.01')-b>F('.027')
assert mass>F('.00671')
assert 2*mass/(4+w[0])>F('.0033')
print('transport lower coefficient',float(mass),'conditional factor',float(2*mass/(4+w[0])))

