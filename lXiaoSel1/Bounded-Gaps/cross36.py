"""Finite inequalities and coarsening identities of cross36.md.
Does not verify the upstream distribution theorems or a new bound on H1.
Run py -3 -B cross36.py
"""
from fractions import Fraction as F
from itertools import product
from math import factorial,prod
assert __debug__
def r(x):return F(str(x))
def upper(x,places=12):return f"{-(-x*10**places//1)/10**places:.{places}f}"
a,b,d,I,T,c,h=map(r,[.42575,.148,.274,.3601,.5314,.335,.535])
l=1-2*a
d0=r(.000011)
assert b<l and 3*b>a and 7*b>1 and a/2<d<2*l
assert 1-3*a/2>max(I,d) and (4*a-1)/3<d
assert a+T<1 and T-r(.49999)<r(.033) and l+r(.1255)==d
assert 2*d<1-a and 1-3*d>0 and 2*a+d>1
om=(T-r(.5))/2+r(.00000005)
eps=F(1,10**8)
assert max(12*om+6*d0,16*om+7*d0,r(.3)+8*om+r(3.2)*d0)<a-r(.0001)
assert r(.25)+7*om+2*d0<I and r(.932)+4*om+2*d0<1
assert 12*T-5-3*r(.466)+r(.000755023)<-r(.020)
assert a-r(.000000001)-r(.3646)-3*eps>r(.055)
assert 1-r(.466)-T-6*eps>r(.0025)
assert 4*T-2>r(.0985)
assert a-r(.000000001)+2-4*(T+r(.000000002))-2*d0-58*eps>r(.3001)
emp=[]
for Q,s,t in product([T-r(.000000002),T+r(.000000002)],[r(.2629)-d0,r(.2629)],[F(0),r(.12551)]):
 u=Q-s; k=1+u-2*Q-t; m=u-s
 assert u>6*t/7
 v=[2*t-k-2*m,2*t-s-2*m,t-k-m,2*t-k-m+(k-u)/2]
 for j in [t,2*t-u/3+(d0-6*t/7)/3]:
  v.extend([j+(s-2*k)/3,j+(k+u-s)/3])
 emp.extend(Q-F(1,2)-s/4+(2*t+z+w)/12 for z,w in product([F(0),2*t-s],v))
 assert max((t+3*Q+s)/2-1,t+3*Q/2-1)<-r(.008)
assert max(emp)<-r(.00008)
print(len(emp),"powers; maximum <=",upper(max(emp)))

def part(n):
 if n==0:yield ();return
 for p in part(n-1):
  for i,u in enumerate(p):
   yield p[:i]+(u+(n-1,),)+p[i+1:]
  yield p+((n-1,),)
def mob(p):return prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in p)
def f(y):
 k=len(y)
 if k==1:return F(1)
 if k==2:return c*int(min(y)>=d)
 if k==3:return (3*c-2)*int(min(y)>=d)
 if k==4:return h
 if k==5:return 10*h+20*c-24
 raise AssertionError
def inv(y):
 return sum(mob(p)*f([sum(y[i] for i in B) for B in p]) for p in part(len(y)))
for y in [(F(1,5),)*5,(F(1,3),)*3,tuple(map(r,[.152,.211,.212,.212,.213])),tuple(map(r,[.275,.3,.425]))]:
 assert sum(y)==1 and inv(y)==0
assert len(list(part(5)))==52 and f((F(1,5),)*5)==r(-11.95)
print('coarsenings: 3/5 cancellation checked on four sample profiles')

# upper log by a positive odd series
u=a*(1-d)/(d*(1-a));z=(u-1)/(u+1)
assert 0<z<F(1,2)
m=24
L=2*sum(z**(2*j+1)/(2*j+1) for j in range(m))+2*z**(2*m+1)/((2*m+1)*(1-z*z))
v3=((1-3*d)**2-3*(1-a-2*d)**2)/12
p3=d*(1-d-a)*a
v4=(5*a-2)**3/72
p4=(1-2*a)**2*a*(3*a-1)
v5=(5*a/2-1)**4/1080
p5=(1-2*a)*(a/2)**4
assert 5*a>2
assert p4<=(1-F(3,2)*a)*(a/2)**3
assert p5<=min(F(1,5)**5,((1-3*a/2)/2)**2*(a/2)**3,((1-a)/3)**3*(a/2)**2,((1-a)/3)**4*(4*a-1)/3)
terms=[c*c*L,(3*c-2)**2*v3/p3,h*h*v4/p4,(10*h+20*c-24)**2*v5/p5]
for i,u in enumerate(terms,2):print(i,'<=',upper(u))
assert sum(terms)<r(.15625) and r(.15625)/r(1.15625)==F(5,37)
print("composite square <=",upper(sum(terms)),"; projected factor < 5/37")
