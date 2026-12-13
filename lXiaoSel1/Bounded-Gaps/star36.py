"""Checks for the nested small-star signal. Paper dependencies in star36.md.
Run py -3 -B star36.py. No network, floating point or external packages.
"""
from itertools import product
from math import factorial as fac
from fractions import Fraction as F
assert __debug__
T,a,b,d,L,I,H,g,eps=map(F,('.53296','.432','.1359','.257','.2025','.36545','.3924','.000011','.00000001'))
ell=1-2*a;nu=1-3*a/2
A=F('.0355');beta=F('.1737')
w=(T-F('.5'))/2+F('.00000005')
lo=T-F('.000000002');hi=T+F('.000000002')
gamma=a-F('.000000001')
def ceil(v):return -(-v*10**12//1)
def audit():
    assert b<ell and 7*b<1<8*b
    assert b>F('.12') and a+hi<1 and T-F('.49999')<F('.033')
    assert 2*beta+3*F('.057')<lo and 3*beta<lo
    assert 2*beta-F('.057')<F('.300')
    assert max(12*w+6*g,16*w+7*g,F('.3')+8*w+F('3.2')*g)<gamma-F('.0001')
    assert F('.932')+4*w+2*g<F('.999')
    assert F('.25')+7*w+2*g<I and F('.466')<F('.5')-2*w
    assert gamma-2*beta-3*eps>F('.084') and lo-F('.466')>F('.066')
    assert 1-F('.466')-hi-6*eps>F('.001')
    assert gamma+2-4*hi-2*g-58*eps>F('.3001')
    assert 4*lo-2>F('.0985')
    e=F('.000071')
    gamma1=F('.466')-F('.000000001')
    hat=2*hi-1+e
    assert hi-gamma1+e<F('.068') and 2*hi-gamma1+e<F('.601') and hat<F('.066')
    assert 12*T-5-3*F('.466')+F('.000755023')<-F('.0017')
    assert 2*hat-gamma1+e<-F('.333')
    assert hat-2*(T-F('.49980')-F('.000061'))<-F('.0002')
    assert I< a-F('.001') and F('.54')>hi
    assert d-ell==F('.121')
    ps=[];cent=[]
    for Q,s,t in product([lo,hi],[F('.26493')-g,F('.26493')],[F(0),F('.12101')]):
        u=Q-s;k=1+u-2*Q-t;m=u-s
        assert u>6*t/7
        v=[2*t-k-2*m,2*t-s-2*m,t-k-m,2*t-k-m+(k-u)/2]
        for j in [t,2*t-u/3+(g-6*t/7)/3]:
            v.extend([j+(s-2*k)/3,j+(k+u-s)/3])
        ps.extend(Q-F(1,2)-s/4+(2*t+z+r)/12 for z,r in product([F(0),2*t-s],v))
        cent.extend([(t+3*Q+s)/2-1,t+3*Q/2-1])
    print("sixth and central powers",len(ps),ceil(max(ps)),ceil(max(cent)))
    assert max(ps)<-F('.00008') and max(cent)<-F('.007')
    # Four smooth factors and three smooth factors
    assert 1-a-I>L and 3*I-2*nu<H and a-L<d
    assert a-2*ell<L and d<2*ell and (3*a-1)/2<L
    assert L<a-L<d<nu<H<2*L<a
    # classification of 5 or more true labels
    assert 4*b>a and 2*b>d
    assert (4*a-1)/3<d and (4*a-1)/3<nu and 5*L>1
    assert 1-2*a+b>d and (3*a-1)/2<L
    assert 1-2*a+3*b>a and a-2*b<L
    assert F(4,3)*(1-a)+2*b>1 and 1-5*a/3>d
    assert b>F('.134') and ell<b+F('.001')
    print("cut",7375*2*F('.296')/8192,"mixed",14665*F('.296')/8192)
def parts(k):
    if k==0:yield ();return
    for row in parts(k-1):
        for i in range(len(row)):yield row[:i]+(row[i]+(k-1,),)+row[i+1:]
        yield row+((k-1,),)
def combinatorics():
    for k,ones,expected in [(5,0,-24),(5,1,-18),(5,2,-8),(6,1,-120),(7,0,-720)]:
        gen=0;cor=0;count=0
        for p in parts(k):
            s=len(p)
            if s<=4:gen+=(-1)**(s-1)*fac(s-1)
            if s==3 and all(len(u)>=2 or u[0]<ones for u in p):
                n=sum(2**(len(u)-1)-1 for u in p)
                cor+=2*(n-1);count+=1
        print("cases",k,ones,"base/count/add/net",gen,count,cor,gen+cor)
        assert gen+cor==expected
def price():
    # F_3 large triangle, F_3 small star and F_4 accompanying correction
    assert d<a and 3*d<1 and 2*d<1-a and 2*a+d>1
    v=(1-3*d)**2-3*(1-a-2*d)**2
    D=2*v/(12*d*(1-d-a)*a)
    # star at middle y: x,z >= M(y),2M(y) with M=max(L,1-a-y)
    w0=a-2*L;B=1-a-L
    assert nu<B<H<1-3*L and w0>0
    # upper step at mesh .0001 to keep cuts in individual subset sums
    step=F('.0001')
    V=F(3,4)*w0**2
    p=min(nu*a*a/2,B*L*a,B*(a-L)*2*L,(1-3*L)*L*2*L)
    star=2*(V/p+2*step*(H-nu)/(L*nu*2*L))
    # split the middle prime label into two unordered parts > b
    z=(H-2*b)/H
    assert 0<z<F(1,2)
    ln=2*sum(z**i/i for i in range(1,80,2))+2*z**81/(1-z*z)
    four=star*ln
    p5=(1-2*a)*(a/2)**4
    assert p5<=min(F(1,5)**5,((1-3*a/2)/2)**2*(a/2)**3,((1-a)/3)**3*(a/2)**2,((1-a)/3)**4*(4*a-1)/3)
    bal=24*(5*a/2-1)**4/(1080*p5)
    u=(3*a-1)/2-b
    single=8*u**4/(fac(3)*(1-2*a+b)**2*b**3)
    r=a-3*b
    alltop=18*r**4/(fac(4)*(1-2*a+2*b)*b**4)
    six=120*r**5/(fac(5)*(1-5*a/3)*b**5)
    seven=720*(1-7*b)**6/(fac(6)*fac(7)*b**7)
    parts0=[D,star,four,bal,single,alltop,six,seven]
    print("prices 1e-12",*[ceil(z) for z in parts0])
    print("total",ceil(sum(parts0)))
    assert sum(parts0)<F('.276')
    return sum(parts0)
if __name__=="__main__":
    audit();combinatorics();price()
