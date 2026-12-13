"""R39 paired boxes: exact rational checks of the fixed power margins."""
from fractions import Fraction as F
assert __debug__
a,b,d,m,k=map(F,('.18','.181','.04','.1','.13'))
u=(1-d)*(1-b)
assert d+(1-d)*b<F('.25')
assert (1-b)*F('.22')>a
assert (1-d)*a-m>F('.072')
assert u/2-m-2*k>F('.03')
# Lower and upper logarithm bounds at fixed arguments.
def logs(x):
    t=(x-1)/(x+1)
    assert 0<t<F('.5')
    s=2*sum(t**i/i for i in range(1,32,2))
    return s,s+2*t**33/(33*(1-t*t))
lo=logs(b/a)[0]
l,h=logs(F(2))
scales=(b-a)/l
one=h/((1-d)*a)
assert lo>F('.00554')
assert scales<F('.0015') and one<F('4.02')
assert (F('.0055')-F('.0015')*F('.1'))/F('4.02')>F('.0013')
print('multiplier upper',float(d+(1-d)*b),'minimum factor',float((1-b)*F('.22')))
print('first class exponent',float((1-d)*a-m),'last class exponent',float(u/2-m))
print('common neighbours exponent',float(u/2-m-2*k))
print('mass lower',float(lo),'scales upper',float(scales),'per-scale upper',float(one))
print('good scales lower',float((F('.0055')-F('.0015')*F('.1'))/F('4.02')))

