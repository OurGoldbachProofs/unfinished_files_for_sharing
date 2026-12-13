"""R35. Directed validation of the dual feasibility and scalar obstruction.
Uses integer arithmetic for series and Fraction for the endpoint ledger.
"""
from fractions import Fraction as F
from math import factorial as fac, comb
assert __debug__
S=10**16
def div(a,b,up):
    assert a>=0 and b>0
    return (a+(b-1 if up else 0))//b
def arc(z,c=F(1),up=False):
    # Integral of log((1+v)/(1-v))/(c-v) from 0 to z.
    z,c=F(z),F(c)
    assert 0<=z<c<=1 and 3*z<=2*c
    p,q=z.numerator,z.denominator
    a,b=c.numerator,c.denominator
    val=h=0
    w=S
    for j in range(1,101):
        w=div(p*w,q,up)
        h=div(p*b*h,q*a,up)+div(2*(j%2)*b*w,j*a,up)
        val+=div(h,j+1,up)
    v=F(val*p,S*q)
    if up: v+=2*z*(z/c)**101/(1-z/c)
    return v
def lograt(v,up=False):
    v=F(v)
    assert 1<=v<=6
    z=(v-1)/(v+1)
    p,q=z.numerator,z.denominator
    w=div(S*p,q,up)
    a=0
    for j in range(1,100,2):
        a+=div(2*w,j,up)
        w=div(w*p*p,q*q,up)
    return F(a,S)+(2*z**101/(101*(1-z*z)) if up else 0)
def m3(a,up=False):
    return arc((1-3*a)/(1-a),up=up)
def g3(a,up=False):
    return arc(1-4*a,1-2*a,up=up)
def lower(k,a):
    # Jensen with the exact arithmetic average of the simplex product.
    t=max(F(0),1-k*a)
    p=sum(F(comb(k,j)*fac(k-1),fac(k+j-1))*a**(k-j)*t**j for j in range(k+1))
    return t**(k-1)/(p*fac(k)*fac(k-1))
def five_high(a):
    return F(11,10)*max(0,F(1,2)-3*a)**3/(18*a**3)
D=F('2.269')
assert D*m3(F(1,5),True)<1 and m3(F(1,5),True)<F('.407')
assert lograt(F(7,2),True)<F('1.254')
assert lograt(3,True)<F('1.1')
r=F(1,6); u=F(1,3); A=F(1,432); B=F(1,256)
mean=u**3/(fac(4)*fac(3)*lower(4,r))
chord=u**3/(fac(4)*fac(3))*(A+B-mean)/(A*B)
assert chord<F('.079')
assert F('1.254')+3*F('1.7')*chord<F('1.7')

def price(a):
    return F(7,2)*lograt(3,True)-4*lograt(6*a/(1-a))+(F('.08871853282407') if a<F('.18') else F('.10847357958622'))
def mlow(a):
    m2=lograt((1-a)/a)
    m4,m5=[lower(k,a) for k in (4,5)]
    return m2+3*m3(a)-2*g3(a,True)+m4+13*m5
N=42000
assert N%420==0 and N%50==0
worst=F(-20);loc=0
by={}; wide=F(-20)
for i in range(N//7,N//4):
    a,b=F(i,N),F(i+1,N)
    value=price(a)-mlow(b)+2*five_high(a)
    small=value+F('.3')*(6*lower(5,b)-five_high(a))
    wide=max(wide,small)
    if value>worst:worst=value;loc=i
    key=0 if a<F(1,6) else (1 if a<F('.18') else 2)
    by[key]=max(value,by.get(key,-1))
print('T3(5), largest cell start, upper for margin, by segment',
      float(m3(F(1,5),True)),loc/N,float(worst),[float(v) for v in by.values()])

assert worst<F('-.00970')
assert by[1]<F('-.01489')
assert by[2]<F('-.02997')
a=F(1,6)
g=m3(a)-g3(a,True)
G=m3(a,True)-g3(a)
assert 2*g>F('.84132') and 2*G<F('.84134')
print('at 1/6 no-giant triple and calibrated dual loss',float(g),float(2*g+6*D*F('.000874477749586')))

print('v >= 1.7 upper for margin:',float(wide))
assert wide<F('-.006')

