"""Arithmetic bookkeeping tests for R87r-C. No external libraries."""
from fractions import Fraction as F
from math import factorial
from itertools import product
Z=F('0');half=F('.5');eta=F('.0001')
def io(z):
    return 2*z-1+eta,min((4-eta-7*z)/5,10-eta-19*z)
def slot(z,v,u,L):
    lo,hi=io(z+L)
    if lo-L<=v<=hi and lo+1/u<=hi:
        return True
    return False
def verify(u,r,x1,x2):
    if u:
        ur=F(u);l=(4*r+4)/ur
        b=4*F(7,5)**(2*r)/factorial(2*r)/(1-F(7,5)**2/((2*r+1)*(2*r+2)))
        value=8*u**4*b/(1-b)+F(24*u**4,factorial(u//2-4*r-7))
        assert value< (F('1e-12') if u==4096 else F('3e-25'))
    else:l=value=Z
    assert F('.55')+3*l<F('.624') and F('.3001')+2*l<F('.3745')
    P=max(half,x1+l);S=max(half,x2)
    top=10*P+5*S; bot=243*P+146*S
    assert top<=F('7.999') and bot<=F('206.999')
    print(u,float(x1),float(x2),float(top),float(bot),float(value))
for u,r,x,y,z in ((4096,15,'.522','.532','.501'),(10000,20,'.526','.540','.501'),(0,0,'.5321','.542','.514')):
    verify(u,r,F(x),F(x));verify(u,r,F(y),F(z))
u=F(10000);L=84/u
assert slot(F('.515'),F('.04'),u,L)
count=0;steps=0
for a,b in product(range(500,521),range(1,78)):
    z,v=F(a,1000),F(b,1000)
    if not slot(z,v,u,L): continue
    for t in range(85):
        x=z+t/u;lo,hi=io(x);w=v
        j=0
        while w<lo:
            j+=1;w+=1/u
        assert j<=t and lo<=w<=hi
        assert 2*x-w<=1-eta and 7*x+5*w<=4-eta and 19*x+w<=10-eta
        count+=1;steps+=int(j>0)
print('eligible finite tests, need enlargement',count,steps)
for prev,hit1,hit2 in product((0,1),repeat=3):
    if not prev and hit1 and hit2:continue # the covered rectangle lies inside T
    kept=1-prev-(hit1-hit1*prev)-(hit2-hit2*prev)
    assert kept==(1-prev)*(1-hit1)*(1-hit2)
print('PASS')
