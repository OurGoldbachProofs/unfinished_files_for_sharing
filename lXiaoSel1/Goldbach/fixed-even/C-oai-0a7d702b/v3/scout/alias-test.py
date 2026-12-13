import numpy as np
import mpmath as mp
k0=lambda x:float(mp.besselk(0,float(x)))
from numpy.fft import rfft,irfft

from numpy import pi,cos,cosh,log,exp
M=lambda t:k0(2*cos(t))/(2*pi)
a=M(.5)/(2*M(1.5));print('a',a,M(.5),M(1.5))
def g(y):
 return float(mp.besselk(1j*y/2,1).real)/(2*pi)
def W(x):
 return 0 if x==0 else (x/a)**(-.5)*g(log(x/a))**2/(a*M(.5))
print([(x,W(x)) for x in (.01,.05,.1,.5,.9,1,2,3,4,5,6,8,10,15,20,40,100)])
delta=1/4096
x=np.arange(delta,65,delta)
y=log(x/a)
G=0
for v in np.arange(.005,4,.01): G=G+.01*exp(-cosh(2*v))*cos(y*v)/pi
f=np.r_[0,(x/a)**(-.5)*G**2/(a*M(.5))]
conv=irfft(rfft(f,n=2*len(f))**2,n=2*len(f))*delta
F=conv[4096:65*4096:4096]
print('F',F[:9]);print('signed total partial',np.cumsum((2-np.arange(1,65))*F)[[0,1,2,4,7,15,31,63]])

def wt(xs):
 ys=log(xs/a)
 G=0.
 for v in np.arange(.01,4,.02):G=G+.02*exp(-cosh(2*v))*cos(ys*v)/pi
 return (xs/a)**(-.5)*G**2/(a*M(.5))
z=np.arange(1,100001)
def sieve(x):
 factors=np.ones(len(x))
 for p in range(3,len(x)+1,2):
  if factors[p-1]==1:factors[p-1::p]*=p/(p-1)
 return factors
factors=sieve(z)
print('weighted s up to 64',np.cumsum((2-z[:64])*F*factors[:64])[[0,1,2,4,7,15,31,63]])
print('norms',sum(f[:4096])*delta, sum(f[:4096*2])*delta)
ys=wt(z)
print('simple tail',np.cumsum((z-2)*ys*factors)[[63,99,299,999,2999,9999,29999,99999]])
print('signed approximate',np.cumsum((2-z)*np.r_[F,2*ys[64:]]*factors)[[63,99,299,999,2999,9999,29999,99999]])
for J in [1,2,3,5,10,15,20,32,40,50,60,64]:
 jj=J*4096
 mass=sum(f[:jj])*delta
 mean=sum(x[:jj-1]*f[1:jj])*delta
 print(J, 'mass',round(mass,5),'mean',round(mean,6),'tail', round(.5-mean-2*(1-mass),6))
