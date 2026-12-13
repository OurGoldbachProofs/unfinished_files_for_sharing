"""R36: rational end comparisons. Directed inputs from R34/35; run without -O."""
from fractions import Fraction as F
assert __debug__
def lo(x):
    z=(x-1)/(x+1)
    assert 0<=z<=F('0.5')
    return 2*sum(z**j/j for j in range(1,66,2))
def hi(x):
    z=(x-1)/(x+1)
    return lo(x)+2*z**67/(67*(1-z*z))
def l(v):
    r=min((1-v)/2,1-5*v/2)
    return 2*lo(r/F('.18')-1)/r
def k(v):
    return 2/min(F('.6'),1-v,(1+v)/2)
mass=F('2.497421')
cl=F('2.119175')
ca=F('5.737627')
U=F('6.738316')
V=F('6.7367169')
q=F('3.269')
v=F('.18')
assert hi(1/F('.57'))<F('.57')
assert l(F('.25'))>F('.4268')
assert 2*lo(F('.405')/F('.19')-1)/F('.405')>F('.60')
assert V-k(F('.47'))>F('2.9631') and V-k(F('.50'))>F('2.7367')
assert V-k(v)>F('3.3468') and V-ca>F('.999089')
cost=max((k(v)-V+ca)*F('.57')/v,(k(F('.5'))-V+ca)*2)
assert cost<F('7.571')
for sd,sa,sh,sg,sfloor,sprofit in [
    ('.47','.07976','5.737','0.01','-2.22411','.0025'),
    ('.5','.35226','5.7','1/30','-2.10408','.0059')]:
    d,A,h,g=map(F,(sd,sa,sh,sg))
    m=mass-lo((1-d)/d)
    low=F('.999089')*m-F('3.362724')-q*(mass-cl)
    rem=A-(ca-h)*m-F('7.571')*g
    print(float(d), 'cap on reciprocal charge',float(cost),'floor',float(low),'margin',float(rem))
    assert low>F(sfloor) and rem>F(sprofit)
