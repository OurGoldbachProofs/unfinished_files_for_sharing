"""Exact support differences, no prime density estimate. Python 3, assertions on."""
from math import isqrt
from fractions import Fraction as Q
assert __debug__
def factors(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            out.append(p)
            n//=p
    if n>1:
        out.append(n)
    return out

def classes(n,x):
    d=factors(n)
    p=int(len(d)==1)
    def below(q,h):return q**500<=x**h
    k=sum(below(q,136) for q in set(d))
    pf=int(len(d)==len(set(d))==4 and not below(d[0],72) and k==3)
    y0=int(not below(d[0],130))
    y1=int(not below(d[0],77) and sum(below(q,130) for q in set(d))==1)
    return p,pf,y0,y1

def pair(n,x):
    assert x<n<n+2<2*x
    p,f,y,g=classes(n,x)
    P,F,Y,G=classes(n+2,x)
    return p*F+P*f,y*Y-p*P,Q(y*G+g*Y,2)+Q(g*G,4)

def main():
    for x,n,expected in [(10000,15785,(1,0,0)),(10000,10109,(0,1,0)),(10000,10265,(0,0,Q(1,2)))]:
        out=pair(n,x)
        print(x,n,factors(n),factors(n+2),'PF,Y0,Y1',out)
        assert out==expected
    x=10**6;n=1004465
    assert factors(n)==[5,7,11,2609]
    assert factors(n+2)==[919,1093]
    assert 7**500<x**72<11**500<x**136<919**500
    # u=log_X 11<1/5; r1+3r2+u >= 3/5 with r1=log_X 7 and r2=log_X 5.
    assert 11**5<x and (11*7*5**3)**5>=x**3
    # Hence the only mark on n gives one length-two witness. n+2 has C=1.
    assert pair(n,x)==(0,0,0)
    print(x,n,'ZZ=1/2, PF=Y0=Y1=0')
if __name__=='__main__':main()
