"""R32. Outward integer and rational bounds. Run with assertions enabled."""
from fractions import Fraction as R
from math import factorial
assert __debug__
k=R(17,4); a=R('.144'); b=R('.272'); e=R('.00003')
for x,y,z,v in [(a,a,R('.212'),R('.5')),(a,a,b,R('.44')),
                (a,b,b,R('.312')),(R('.184'),b,b,b)]:
    assert x+y+z+v==1
    assert 6*18*k*x*y*z*v>1
f=R('.10639')-(R('.5')-3*a)**3/(36*a**3*R('.5'))
assert f>R('.10053')
# U(1)=.5+log 2. Below 1/2 the integrand is v*(18 v^2-3v-9/4).
# (1-v)^2-3(.5-v)^2=1/4+v-2v^2.
low=R(18,4*16)-R(3,3*8)-R(9,4*2*4)
lg2=sum(R(2, (2*j+1)*3**(2*j+1)) for j in range(20))
assert lg2+R(1,10**18)<R('.694')
# For each v=x/N, v>=1/2, use an upper fixed-point series for log(2v).
# Terms j>=16 have total <=2*(1/3)^33/(33*(1-1/9)) < 1/S.
S=10**15
assert R(18,8*33*3**33)<R(1,S)
def up(c,d):return (c+d-1)//d
def loghi(x,N):
    t=up((2*x-N)*S,2*x+N)
    h=up(t*t,S)
    u=1
    for i in range(1,32,2):
        u+=up(2*t,i)
        t=up(t*h,S)
    return u
def price(N=400000):
    assert N%2==0
    total=0
    for l in range(N//2,N):
        h=l+1
        U=S//2+up(h*loghi(h,N),N)
        c1=up(S*(N+l)*N,l*l)
        # c3 numerator upper takes h, denominator lower takes l.
        t=5*h+N
        c3=up(S*(t*(2*N+h)**2-3*(5*N+h)*N*N)*N, (2*N+h)**2*l*l)
        r=c1-3*S*(N-h)//N+up(c3*(N-l)**2,2*N*N)
        assert r>0
        total+=U*r
    J=R(1,2)+lg2+low-R(total,N*S*S)
    return J
J=price()
ordinary=2*f+2*k*J
print('J lower, f lower, ordinary lower',*[float(x) for x in (J,f,ordinary)])
assert J>R('-.00450') and ordinary>R('.1628')
# Projection tails, smoothing and final pricing.
assert R('6.325')**2>40
assert 2+R('6.325')*e<3
assert (R('1.5')*49+65)*e**2<R('.001')
assert 3*(1+R('.694'))+2*R('.001') < 6
tail=3*k*31*7*1100*R(7**38,factorial(38))
assert tail<R('.00001')
cost=R(0)
for j,c in enumerate([1,6,6,18]):
    vol=(1-R(j,2**j))/factorial(j)
    cost+=3*k*c*(vol*((1+R('.694'))*R('7.825')+151*e)
                      + (R('75.5')*e/factorial(j-1) if j else 0))
print('tail, smoothing coefficient, PF floor',*[float(x) for x in
    (tail,cost,2*(R('.1628')-R('.03')-cost*e-R('.00001')))])
assert cost<1250
assert 2*(R('.1628')-R('.03')-1250*e-R('.00001'))>R('.19')
