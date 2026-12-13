"""R76: exact endpoint arithmetic. Run upstream replays separately."""
from fractions import Fraction as F
assert __debug__
cap=F(10,3)-F(sum([14699938849160,52407103242165,16631354715032,6285022905990]),10**15)
p,t,g,j=map(F,('1.02014068','.91644309296','.316254','3.570733'))
c=F('.09750953')
assert cap*c<g and F('3.09276')*(p+c)+F('.11410901')<j
a=t-g; b=j+2*g-t
print('cap, triples, a, t-2g, a/(t+j)',*[float(s) for s in (cap,cap*c,a,t-2*g,a/(t+j))])
assert a>F('.600189') and t-2*g>F('.283935') and a>F('.13375')*(t+j)
r=a/(a+b)
q=3*a/(2*b)
print('r, positivity, largest r, q, tolerance',*[float(s) for s in (r,a*a/(t+j),2*a/b,q,q**3*(2*a-q*b))])
assert a*a/(t+j)>F('.08027') and 2*a/b>F('.3652')
for i in ['.154','.25','.274','.365']:
    r=F(i); margin=r**3*(2*a-r*b)
    print(i,float(margin),float(margin/(r*(1+r))**2))
    if i=='.154':assert margin/(r*(1+r))**2>F('.08027')
    if i=='.274':assert margin>F('.006167')
    if i=='.365':assert margin>0
# Heuristic only: normalized class masses P,F,G replaced by independent products.
print('model only',float(p-1),float(p-1-c),float((p-1-c)*(1-c)),float(2*p-1-2*p*c+c*c))
