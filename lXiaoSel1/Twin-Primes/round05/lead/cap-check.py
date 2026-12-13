"""Exact arithmetic for the low-row debit. Python standard library only.
All upper/lower estimates on primes are inputs, NOT checked by this script.
"""
from fractions import Fraction as F
from math import ceil
import json
B = 10**18
def up(x):
    return F(ceil(B*x), B)
def down(x):
    return F((B*x).__floor__(), B)
def log_interval(y):
    # log y = 2 atanh((y-1)/(y+1)). No machine logs.
    assert 1 <= y < 4
    v = (y-1)/(y+1)
    z=v*v
    lo, hi=down(v),up(v)
    s,t=0,0
    n=32
    for j in range(n):
        s+=down(2*lo/(2*j+1))
        t+=up(2*hi/(2*j+1))
        lo=down(lo*z)
        hi=up(hi*z)
    return s,t+up(2*hi/((2*n+1)*(1-z)))

a,theta,tau=F(7,40),F(3,5),F(1,5)
K=F(12,5)
N=4096
J=F(0)
c=F(0)
for j in range(N):
    left=a+(tau-a)*j/N
    right=left+(tau-a)/N
    gmin=down((1+log_interval(1/right-2)[0])/(1-left))
    bmax=up(2*log_interval(theta/left-2)[1]/(theta-right))
    fmax=up(2/((F(4,7)-right)*gmin))
    c=max(c,up(fmax+bmax/gmin))
    J+=up((right-left)*bmax**2/(gmin*left))
assert c < K and J<F(4951,100000)
surcharge=up(F(14,9)-F(8,3)*log_interval(F(3,2))[0])
assert surcharge<F(474316,1000000)
pair=up(F(100,9)+surcharge+J)
clip=up(K*F(10,3)+J)
assert pair<F(1163494,100000) and clip<F(804951,100000)
M=F(2155,1000)
margin=F(26479,10000)-F(13,4)/K-K*M/4
assert margin>F(7,10000)
# Exact replay of upper cap arithmetic, not needed for cancellation.
# Over [0,3/7], use positive log upper polynomial and positive geometric upper.
z=F(3,7)
u=F(10,3)*(1+sum(F((-1)**(j+1+k),j*2**(k+1))*z**(j+k+1)/(j+k+1)
                 for j in range(1,30) for k in range(29)))
assert u<F(3451873,10**6)
out={'cells':N,'upper_f_plus_l':str(c),'upper_J':str(J),'upper_surcharge':str(surcharge),
     'upper_pair':str(pair),'upper_clip':str(clip),'clip_margin':str(margin),
     'upper_total_rough':str(up(u))}
for key,val in list(out.items()):
    if key!='cells':
        out[key+'_display_only']=float(F(val))
print(json.dumps(out, indent=2))

