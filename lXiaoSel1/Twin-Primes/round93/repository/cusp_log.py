"""R93r-C, supplement. Reuse cusp93 constants and rows; only increase the elementary last logarithm."""
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from cusp93 import *
credit=F(0)
old=F(0)
for l,col,_ in records:
    u=min(F(l+1,1000),F('.3045'))
    rate=max(0,F(col-([third]+prev['R3'][:26])[l-278],10**15))
    inc=(u-F(l,1000))/(u*(1-u))*rate
    credit+=inc;old+=inc
    if l<285:
        z=(1-3*u)/(1-2*u)
        zz=(1-3*u)/(1-u)
        assert F(0)<zz<z<F(1)
        assert 1/(1-z)==(1-2*u)/u
        credit+=inc*sum(z**n/n for n in range(1,25))
        old+=inc*sum(zz**n/n for n in range(1,25))
assert credit>F('.00038750328174')
print('old/credit',show(old),show(credit))
c=F('.278')
debit=2*logu(c*(2-5*t0)/(t0*(2-5*c)))+K1*(m3(c)[1]-m3(a)[0]+logu(a*(1-c)/(c*(1-a))))+F(3,20)+price(b,True,1)
def net(beta):
    return prev['T']-debit-price(F(beta),False,1)+credit
for beta in ['.3045','.304502','.304503','.304504']:
    print(beta,show(net(beta)))
assert net('.304503')>F('.00000396') and net('.3045')>F('.00004974')
