"""LD31. All-pairs Mellin certificate. Only integer arithmetic and Fraction.
No external packages. Run under Python 3 without optimization.
"""
from fractions import Fraction as F
from math import factorial as fac, comb
from pathlib import Path
from hashlib import sha256
import sys
assert __debug__
old=Path(__file__).resolve().parents[2]/'round90'/'long-divisors'
assert sha256((old/'energy_check.py').read_bytes()).hexdigest().startswith('222d012f')
sys.path.insert(0,str(old))
from energy_check import P,Q,sqrt_up,sin_lower,exp_upper,bound

B=10**76
# Disc centered at (r+i*s)/B, Euclidean radius e/B. Multiplication may
# use the l1 norm of either center as an upper bound for its modulus.
class C:
    __slots__='r','s','e'
    def __init__(self,r=0,s=0,e=0):
        self.r,self.s,self.e=r,s,e
    def __add__(x,y):return C(x.r+y.r,x.s+y.s,x.e+y.e)
    def __sub__(x,y):return C(x.r-y.r,x.s-y.s,x.e+y.e)
    def conj(x):return C(x.r,-x.s,x.e)
    def __mul__(x,y):
        h=x.e*(abs(y.r)+abs(y.s)+y.e)+y.e*(abs(x.r)+abs(x.s))
        return C((x.r*y.r-x.s*y.s)//B,(x.r*y.s+x.s*y.r)//B,h//B+3)
    def scale(x,n,d=1):
        assert d>0
        if d==1:return C(x.r*n,x.s*n,x.e*abs(n))
        return C(x.r*n//d,x.s*n//d,(x.e*abs(n))//d+3)
    def invert(x):
        assert abs(x.r)>x.e
        q=x.r*x.r+x.s*x.s
        # B* |z^-1 - center^-1| <= B^2 * e/(|r|*(|r|-e)).
        return C(x.r*B*B//q,-x.s*B*B//q,B*B*x.e//(abs(x.r)*(abs(x.r)-x.e))+3)
    def pad(x,err):
        assert err>=0
        return C(x.r,x.s,x.e+int(err*B)+1)
    def upper(x):return F(x.r+x.e,B)
    def lower(x):return F(x.r-x.e,B)
def rat(x,y=0):return C(int(x*B),int(y*B),2)
one=C(B)
def atan(d,n=115):
    a=sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n))
    return rat(a).pad(F(1,d**(2*n+1)))
pi=atan(5).scale(16)-atan(239).scale(4)
assert pi.lower()>P and pi.upper()<Q

def trig(a,t,which):
    assert which in (0,1) and abs(a)+abs(t)<10
    z=pi*rat(a,t)
    b=z*z
    term=z if which else one
    total=term
    for i in range(2+which,249,2):
        term=(term*b).scale(-1,i*(i-1))
        total=total+term
    # All omitted indices >=249, |pi*z| here means |pi*(a+i*t)|<32.
    return total.pad(F(2*32**249,fac(249)))

def gamma(d,y,N=16384,m=72):
    # Gamma(d+i*y)/Gamma(d) * (N+d)^(-i*y)
    assert 0<d<1 and abs(y)<9 and m%2==0
    if y==0:return one
    if y<0:return gamma(d,-y,N,m).conj()
    A=N+d
    r,s=B,0
    scale=d.denominator*y.denominator
    x=int(d*scale);w=int(y*scale)
    for i in range(N):
        q=x*x+w*w
        r,s=(r*x+s*w)*x//q,(s*x-r*w)*x//q
        x+=scale
    front=C(r,s,2*N) # roundoff <=sqrt(2) at each contractive step
    # Taylor of (T/A)^(iy), T~Gamma(A,1), at T/A=1.
    mu=[F(1),F(0)]
    cr,ci=F(1),F(0)
    ur,ui=cr,ci
    cost=F(1)
    for j in range(1,m+1):
        if j>=2:mu.append((j-1)*(mu[-1]+mu[-2])/A)
        cr,ci=((1-j)*cr-y*ci)/j,((1-j)*ci+y*cr)/j
        if j<m:
            ur,ui=ur+cr*mu[j],ui+ci*mu[j]
            cost+=abs(cr)+abs(ci)
    # P(T<A/2)<exp(-A/6)<2^(-N//6).
    err=(abs(cr)+abs(ci))*2**m*mu[m]+(1+cost)*F(1,2**(N//6))
    assert err<F(1,10**53)
    return front*rat(ur,ui).pad(err)

def half(a,t,n=270):
    # probability by analytic continuation x1>=.5 at exponent a+i*t
    z=rat(a,t)
    mul=trig(a,t,1).scale(6)*(pi*(one-z)*(one.scale(2)-z)*(one.scale(3)-z)).invert()
    term=(one.scale(4)-z).invert()
    total=term
    for i in range(1,n):
        term=term*(one.scale(4+i)-z).invert().scale(i+3,2)
        total=total+term
    return mul*total.scale(1,16).pad(F(3*comb(n+3,3),16*2**n))

def power(k,d,h):
    # EGF coefficients, multiplied by i!j!, to power k.
    a=[[[one if i==j==0 else C() for j in range(d+1)] for i in range(d+1)]]
    cf=[[comb(i,j) for j in range(i+1)] for i in range(d+1)]
    for s in range(1,k+1):
        out=[[C() for j in range(d+1)] for i in range(d+1)]
        for i in range(d+1):
            for j in range(i+1):
                w=C()
                for v in range(i+1):
                    for u in range(j+1):
                        w=w+(a[-1][v][u]*h[i-v-j+u]).scale(cf[i][v]*cf[j][u])
                out[i][j]=w
                if i!=j:out[j][i]=w.conj()
        a.append(out)
    return a

def leg(k,d,a,t):
    p={};h={};q={}
    den=trig(a/2,F(0),0).invert()
    for i in range(d+1):
        y=t*i
        p[i]=gamma(a,y)
        h[i]=p[i]*(one-half(a,y).scale(k))
        q[i]=gamma(1-a,-y)*trig(a/2,y/2,0)*den*(one+rat(F(0),y/a)).invert()
    for b in p,h,q:
        for i in range(1,d+1):b[-i]=b[i].conj()
    assert q[0].lower()<=1<=q[0].upper()
    assert h[0].upper()<=bound(k)[0]
    return p,h,q

def jp(s,h,a,t,n):
    # 64*integral of w^(s*a+i*h*t) times Taylor sum through n
    scale=a.denominator*t.denominator
    x=scale+int(s*a*scale);y=int(h*t*scale)
    r=j=0
    for i in range(n+1):
        u=32*(i+1)*(i+2)*B*scale
        v=x*x+y*y
        r+=u*x//v
        j-=u*y//v
        x+=2*scale
    return C(r,j,2*(n+1))

def moments(k,v,d=12,n=600):
    a=F(4,k);t=a*v
    p,h,q=leg(k,d,a,t)
    P=power(k-1,d,p)[-1]
    Q=power(k,d,q)
    L={}
    for s in range(k+1):
        for w in range(d+1):
            L[s,w]=jp(s,w,a,t,n)
            if w:L[s,-w]=L[s,w].conj()
    PP=[];QQ=[]
    tail=F(64*3*fac(k)*a**k,2**(k+1)*(k-2)*n**(k-2))
    for r in range(d+1):
        w=C();z=C()
        for i in range(r+1):
            for j in range(r+1):
                weight=comb(r,i)*comb(r,j)
                w=w+(P[r-i][r-j]*h[i-j]).scale(weight)
                for s in range(k+1):
                    z=z+(Q[s][i][j]*Q[k-s][r-i][r-j]*L[s,i-j]).scale((-1)**s*comb(k,s)*weight)
        w=w.scale(1,k**(2*r))
        z=z.scale(1,k**(2*r)).pad(tail*(1+2*r*v/k)**k)
        assert abs(z.s)<=z.e and abs(w.s)<=w.e
        assert w.lower()>0 and z.lower()>0
        PP.append(w)
        QQ.append(z)
    Z=[]
    for r in range(d+1):
        x=sum((QQ[j].scale((-1)**j*comb(r,j)) for j in range(r+1)),C())
        assert abs(x.s)<=x.e
        Z.append(x)
    return PP,Z,QQ
def ex(z,n=92):
    assert 0<z<=10
    a=sum(z**j/fac(j) for j in range(n))
    return a,a+2*z**n/fac(n)
def eff(A,b,cap):
    d=len(A)-1
    t=sum(b**i/fac(i)*A[i].upper() for i in range(d))
    return t+(cap-sum(b**i/fac(i) for i in range(d)))*A[-1].upper()
def bound31(k,v,b,d=12,n=600):
    p,z,q=moments(k,v,d,n)
    exlo,exhi=ex(b)
    A=eff(p,b,exhi)
    Q0=eff(z,b,exhi)/exlo
    a=F(4,k)
    J=F(2**(2*k+2),6*fac(k)**2)/P**2*(Q/(4*a*sin_lower(a/2)))**k
    paid=sqrt_up(J*A*Q0)
    print(k,'%.10g'%float(p[-1].upper()),'%.10g'%float(z[-1].upper()), '%.14g'%float(paid),'%.7g'%float(paid/bound(k)[1]),flush=True)
    return paid
def run():
    total=F(0)
    for k,v,b in [(7,7,55),(9,7,75),(11,8,83),(13,8,90),(15,8,97),(17,9,99),(19,9,99),(21,9,99)]:
        total+=bound31(k,F(v,10),F(b,10))
    K=23
    total+=exp_upper(4*Q/5)/P*(2/P)**K/(1-(2/P)**2)
    total+=2**(K+1)/(P*fac(K)*(K-2))/(1-F(4,(K+1)*(K+2)))
    cap=F(324331,200000)*(total+F('.01516'))
    assert total<F(".076968130") and cap<F(".149400042") and 4-cap>F("3.85059995")
    print(float(total),float(cap),float(4-cap))
if __name__=='__main__':run()