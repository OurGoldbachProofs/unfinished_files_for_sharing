"""Integer/rational enclosures for the gap-two, no-dilation critical test."""
from fractions import Fraction as F
def ln(x):
    z=(x-1)/(x+1)
    assert 0<=z<F(1,2)
    v=2*sum(z**(2*i+1)/(2*i+1) for i in range(23))
    return v, v+2*z**47/(47*(1-z*z))
a,t,T,c,b,d=map(F,['.265','.374','.375','.3739','.390','.62435'])
assert 2*t+a>1 and 4*a>1 and a<c<t<T<b<2*t
assert d+T<1 and 5*d-3*t<2 and 2*a<d<3*a
assert 0<d-c<d-a<2*a and c<1-2*a
l=2/d*ln((d-a)/a)[0]
f=2/d*(b*ln(c/a)[1]-(d-b)*ln((d-a)/(d-c))[0])/(3*b-1)
g=ln((1-T-a)/a)[0]/(1-T)
g2=1/(1-t)
e=2/(F(1,2)-T)*ln((1-c-a)/a)[1]/(c*(1-c))*(b-c)**2/(2*(3*b-1))
w=ln(T/t)[0]
assert l>F('.975629') and f<F('.935594') and e<F('.016124')
for k,x,goal in [(3,g,'.0000093'),(2,g2,'.000127')]:
    net=(l-f)*x-e
    print(k,'lower',float(l),'upper',float(f),'density',float(x),
          'before high label',float((l-f)*x),'high label',float(e),
          'local margin',float(net),'global margin',float(net*w))
    assert net*w>F(goal)

