"""R97r-C. Rational window, exact arithmetic examples. Not a sample asymptotic."""
from fractions import Fraction as F
from math import isqrt,prod,gcd
assert __debug__
def ln(x):
    y=(x-1)/(x+1)
    assert 0<y<1
    lo=2*sum(y**j/j for j in range(1,60,2))
    return lo,lo+2*y**61/(61*(1-y*y))
def intervals():
    a=F('.022');b=2-4*a
    lo,hi=(2*(b*v-b+1) for v in ln(b))
    assert F('.65452489114209')<lo<hi<F('.65452489114210')
    assert 0<2-8*F(1,49)<2-8*F(1,99)<3*lo
    assert F(1,49)<a and F('.9892')*a>F('.0216')
    P,Q=(v-F('.01') for v in ln(F(99,98)))
    d,e=F('0.16')-32*Q,F('0.16')-32*P
    assert F('.14932180')<d<e<F('.16092642')
    assert F('.08')-d<-F('.03172774')
    print("1e-14 lower, upper:", [(int(x*10**14//1),-int(-y*10**14//1))
          for x,y in ((lo,hi),(d,e),(F('.08')-e,F('.08')-d))])
    assert 8*(F('.0108')-F('.01'))==F('.0064')
def matrix(P):
    N=prod(P)
    L=len(P);B=[[0]*L for _ in range(L)]
    for d in range(2**L):
        z=[1-2*((d>>i)&1) for i in range(L)]
        if prod(p for p,b in zip(P,z) if b==-1)**2>N:continue
        for i in range(L):
            for j in range(L):
                B[i][j]+=prod(z)*z[i]*z[j]
    return B
def examples():
    X=2**400;p,r,s=17,547,65537
    assert X<p**100 and p**2500<=X**27 and p*p<r<s
    assert r**500*p**11>X**11 and (r*s)**2*p<X
    for y in (p,r,s):assert all(y%a for a in range(2,isqrt(y)+1))
    A=p*r*s;u=188
    for h,inc,w in ((-2,205,11),(2,716,3)):
        q=(X//(A<<u)+inc)*(1<<u)+1
        assert q<1<<(2*u) and pow(w,(q-1)//2,q)==q-1
        n=A*q;k=n+h
        assert X+3<k<2*X-3 and gcd(k,30)==1 and gcd(k,7*11*13*17*19*23)>1
        assert q>r*s and (n+2*h)%3==0
        assert matrix([r,s,q])==[[0,4,0],[4,0,0],[0,0,0]]
        assert not any(map(any,matrix([p,r,s,q])))
        print('h, qbits, F4, F3 numerator mixed coefficient, nu_p:',h,q.bit_length(),0,8,0)
if __name__=='__main__':intervals();examples()
