"""R87: rational interval verification of one edge-mixing coefficient."""
from fractions import Fraction as Q
from math import factorial as fact, comb
from decimal import Decimal as D,getcontext
getcontext().prec=58
def out(z):return D(z.numerator)/D(z.denominator)
u,r,s,g=10000,20,4913,40
h=u-s; j0=s-g
assert s==u//2-4*r-7 and j0==4873
br=2*Q(7,10)**(2*r)/fact(2*r)/(1-Q(49,100*(2*r+1)*(2*r+2)))
tv=16*u*s*br/(1-br)
z=Q(u-2*j0,u)
N=20
num=2*sum(z**(2*i+1)/(2*i+1) for i in range(N))
numerr=2*z**(2*N+1)/(2*N+1)/(1-z*z)+3*Q(h+2,fact(g))
lower,upper=num-numerr,num+numerr
J=22
mom=[Q(1)]
for j in range(1,J+2):
    assert Q(g+2,g+1)**j/(g+1)<Q(1,2)
    mom.append(sum(comb(j,a)*mom[a] for a in range(j))/j)
def tail(j):return Q(2*(g+1)**j,fact(g))
coef=Q()
err=Q()
for j in range(J+1):
    c=Q(1,s**(j+1))+Q((-1)**j,h**(j+1))
    assert c>0
    I=h*mom[j]+(g**(j+1)-mom[j+1])/(j+1)
    E=h*tail(j)+(g**(j+1)*tail(0)+tail(j+1))/(j+1)
    coef+=c*I
    err+=c*E
err+=2*Q(h+g,s)*Q(g,s)**(J+1)/(1-Q(g,s))
clo,chi=coef-err,coef+err
llo,lhi=lower/chi,upper/clo
assert Q(24,1000)<llo<lhi<Q(25,1000)
print("N",out(lower),out(upper))
print("J",out(clo),out(chi))
print("lambda",out(llo),out(lhi))
print("tv",out(tv))
rational=Q(int(llo*10**42),10**42)
budget=tv+(lhi-rational)*chi
print("fixed rational",out(rational),"charged",out(budget))
assert tv<Q(1,10**44) and budget<Q(1,10**40)

