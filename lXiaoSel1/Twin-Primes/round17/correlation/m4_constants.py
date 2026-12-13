"""R17c: rational bounds for the two continuous measures. No external packages."""
from fractions import Fraction as Q


def log_bound(x):
    z = (x-1)/(x+1)
    s = sum(2*z**(2*k+1)/(2*k+1) for k in range(30))
    return s, s+2*z**61/(61*(1-z*z))


c3 = sum(Q(2, (2*j+1)*(2*j+n+2)*2**(2*j+n+2))
         for j in range(20) for n in range(20))
c3hi = c3+Q(4, 3)*(Q(1,4**20)+Q(1,2**20))
c4hi = Q(5,144)
a, b = log_bound(Q(8,3))
c, d = log_bound(Q(4))
e = Q(1,10**12)
assert Q(".4060") < c3 < c3hi < Q(".4062")
assert Q("1.386") < a+c3 < b+c3hi < Q("1.388")
assert Q("2.792") < 1+c+c3 < 1+d+c3hi+c4hi < Q("2.828")
assert Q(".574") < a-c3hi-e < b-c3+e < Q(".576")
assert Q("-.021") < -1+c-c3hi-e < -1+d-c3+c4hi+e < Q(".016")
assert (4*Q(".8")**500 + 5*Q(10)**-16
        + 2*Q(10)**-15*Q("2.12")**4)/Q(".60") < 7*Q(10)**-14
assert 2*Q(".576")*Q(".021") < Q(".025")
ml, mh, fl, fh, rl, rh = map(Q, ("3.718","3.767","1.386","1.388","2.792","2.828"))
jl, jh = 2*fl*(ml-rh), 2*fh*(mh-rl)
cl, ch = (ml-1)**2-2*fh*(ml-rl), (mh-1)**2-2*fl*(mh-rh)
assert Q("2.467") < jl < jh < Q("2.707")
assert Q("4.816") < cl < ch < Q("5.054")
assert Q(".329") < Q(".574")**2 < Q(".576")**2 < Q(".332")
top = Q(2)/Q(".531")
assert Q("2.21")+Q("4.46") - top*(top-2) > Q(".016")
print("continuous model; interval endpoints rounded for display")
for key,u,v in [("c3",c3,c3hi),("J+",jl,jh),("C+",cl,ch)]:
    print(key,float(u),float(v))
