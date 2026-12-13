"""CC, SQ and the anchored numerical transfer. Exact except display."""
from fractions import Fraction as F
from itertools import product
R=10**6; D=F(200,203); k=F(200,51); tau=F(5,10000); lam=F(5,100000)
t=(D-tau-2*lam)/k-F(1,R-2)
# Since t=a^2+delta, bound 1-t/(1-sqrt(t)) from above at sqrt(t) lower.
a=F(5010763685,10**10)
assert a*a<t<(a+F(1,10**10))**2
g=k*(t-(1-t/(1-a))**2)/4
av=g*F(9,10)/D
p=(av-F(19,10000))/(1-F(19,10000))
assert g>F(42210,10**7) and av>F(38558,10**7) and p>F(195,10**5)
print("threshold, gap, anchor average, anchor fraction",*[float(x) for x in (t,g,av,p)])
def caps(v):
    return [a*(1-b) for a,b in zip(v,v[1:]+v[:1])]
def cc(s):
    t=s*s
    if s<=F(1,2):return 4*t,[F(1,2)]*4
    if s<1-t:return 3*t+(1-t/(1-s))**2,[t/(1-s),s,1-s,1-t/(1-s)]
    return 1+t*t,[0,1,1-t,t]
def sq(t):
    R=min((1-t)**2,max(0,4*t-1-t*t))
    return ((1+t*t)**2+4*t*t+2*(1+t*t-4*t)*R+R*R)/4
for j in range(201):
    s=F(j,200);m,v=cc(s)
    assert all(0<=x<=1 for x in v)
    assert sum(min(s*s,y) for y in caps(v))==m
    assert sq(s)>=F(1,4)+F(1216575,10**6)*s**2
n=16
sc=[]
for j in range(33):
    s=F(j,32);m=cc(s)[0]
    sc.append((j*j,m.numerator,m.denominator))
# Exact grid: capacities are in 256ths, demands in 1024ths.
cnt=0
for v in product(range(n+1),repeat=4):
    C=[a*(n-b) for a,b in zip(v,v[1:]+v[:1])]
    S=sum(C);Q=sum(i*i for i in C)
    assert 4*Q>=S*S
    if S>256:assert 10**6*(Q-2**14)>=1216575*(S-256)*256
    cv=[4*x for x in C]
    for h,a,b in sc:
        assert b*sum(min(h,y) for y in cv)<=1024*a
    cnt+=1
print("CC equality 201, capacity vectors",cnt,"cutoffs",len(sc))
# Monotone contact bracket for SQ; numerator is negative.
a=F(44245599,10**8);b=a+F(2,10**8)
assert (1+b)*(1-b)**3<F(1,4)<(1+a)*(1-a)**3
lo=2+((1-b)**4-F(1,4))/(a*a)
hi=2+((1-a)**4-F(1,4))/(b*b)
assert F(1216575,10**6)<lo<hi<F(1216576,10**6)
for k in (F(18,5), F(16,5)):
    gap=k*lo+k*k*(F(1,4)-lo)/4-1
    assert (k-1)/gap<(F(1049,100) if k==F(18,5) else F(526,100))
    print("SQ price",float(k),"lower gap",float(gap),"threshold upper",float((k-1)/gap))
