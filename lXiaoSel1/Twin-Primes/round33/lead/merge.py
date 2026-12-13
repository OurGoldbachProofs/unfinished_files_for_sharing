"""R33. Exact endpoint and integral bounds; no binary float used in any test."""
from math import factorial
from fractions import Fraction as F
assert __debug__
k=F(17,4)
a=F(".144")
f=F(".10639")-(F(".5")-3*a)**3/(36*a**3*(1-3*a))
assert f>F(".1012")
tail=3*k*32*7*1100*F(7**38,factorial(38))
assert tail<F(".00001")
S=10**15
lg=sum(F(2,(2*j+1)*3**(2*j+1)) for j in range(20))
assert F(18,8*33*3**33)<F(1,S) and lg+F(1,10**18)<F(".694")
def up(x,y):return (x+y-1)//y
def loghi(h,N):
    z=up((2*h-N)*S,2*h+N)
    z2=up(z*z,S)
    t=1 # neglected atanh tail from power 33
    for i in range(1,32,2):
        t+=up(2*z,i)
        z=up(z*z2,S)
    return t
def bounds(e,N=100000):
    assert N%2==0 and 0<e<=F(1,4400)
    lam=F(23,19)*e
    c,d=lam.numerator,lam.denominator
    g=1/(1-4*lam)
    # R(1), then low integral of R(v)*(6v-9g*(1/4+v-2v^2)).
    J=F(1,2)+lg-(1+F(".694"))*lam/2
    A=1+F(".694")
    for i,r in enumerate([F(1,4),1,-2]):
        v=6*int(i==1)
        t=9*g*r
        J+=(v-t)*(F(1,(i+2)*2**(i+2))-lam/F((i+1)*2**(i+2)))
        A+=(v+t)*F(1,(i+1)*2**(i+1))
    total=cost=0
    for l in range(N//2,N):
        h=l+1
        log=loghi(h,N)
        R=S//2+up((2*h*d-c*N)*log-c*N*S,2*N*d)
        c1=up(S*N*((N+l)*d-c*N),l*(l*d-c*N))
        # c1((1-v)/3) evaluated down at v=h/N; numerator up, denominator down.
        w=2*N+h
        small=3*N*S*((3*N+w)*d-c*3*N)//(w*(w*d-c*3*N))
        c3=up(((5*h+N)*d*S-3*c*N*S-small*N*d)*N,l*(l*d-c*N))
        r=c1+up(c3*(N-l)**2,2*N*N)
        assert r>3*S*(N-h)//N and R>0
        total+=R*(r-3*S*(N-h)//N)
        cost+=(S+log)*(r+up(3*S*(N-l),N))
    J-=F(total,N*S*S)
    A=k*(A+F(cost,N*S*S))
    M=2*k*J+(2-4*lam)*g*f
    B=F(0)
    for j,v in enumerate([1,F('6.01'),6,F('18.03')]):
        B+=k*v*(F(88,2**j*factorial(j))+(F(44,factorial(j-1)) if j else 0))
    print('e, f, J, M, A, B:',*[float(x) for x in (e,f,J,M,A,B)])
    for C in (F('3.269'),4):
        price=A*e*F("3.14")*C/2+B*e*e*(C-1)+F(".00001")
        net=M-price
        print('C, net, joint shift:',float(C),float(net),float(F("1.9508")**2-F(".0021")-F('3.6099879500324')+net))
        yield net
for den in (5000,20000,4400):
    ci,bv=bounds(F(1,den))
    limits={5000:(".13035",".12357"),20000:(".15604",".15438"),4400:(".12561",".11789")}
    assert ci>F(limits[den][0]) and bv>F(limits[den][1])
assert F("1.9508")**2-F(".0021")-F('3.6099879500324')>F('.19353')

