"""R96d probe."""
from math import *
import numpy as np
grid=np.arange(.021,.14,.00025)
u,v=np.meshgrid(grid,grid)
u,v=u[v<u],v[v<u]
def price(t,r):
    d=(1-t)/2
    w=d/3
    z=(d-r)/2
    y=t+v
    D=np.minimum(.5+.5*y,1-1.5*y)
    x=D-y
    ok=(u<z)&(x>1/3)&(x>2*r)&(x>r+2*u)
    a=2*z-u-v
    b=np.minimum(4*v,D-t-r-u-v)
    gain=0
    mask=(a<4*v)&(b>2*v)&ok&(b>a)
    M=lambda c,v:2/c*np.log(c/v-1)
    gain=.00025**2*np.sum((M(b[mask],v[mask])-M(np.maximum(a[mask],2*v[mask]),v[mask]))/(u[mask]*v[mask]))
    return gain
total=0
for t in np.arange(.206,.234,.001):
    w=(1-t)/6
    a=price(t,w)
    price0=.5*a*a*w*w/2.775
    total+=price0*4*t/w*.001
    print("%.3f %.6f %.7f %.7f %.7f"%(t,a,price0/w,price0/w*4*t,total))

