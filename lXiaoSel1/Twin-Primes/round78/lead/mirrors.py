"""Same rough dyad, two reflected phases. Pure rational decisions."""
from fractions import Fraction as F
assert __debug__
S=10**14
N=300000
def hi(a):
    # R35 upper half of masses(a). Integer interval bounds.
    assert (a*N).denominator==1
    d=int(a*N)
    ceil=lambda x,y:(x+y-1)//y
    h=[0]*d+[ceil(S*N,i) for i in range(d,N)]
    for j in range(2,int(1/a)+1):
        b=[0]*d;t=0
        for i in range(d,N):
            t+=h[i-d]
            b.append(ceil(t,i))
        yield F(t,S*N)
        h=b

m2,m3,m4,m5=hi(F(17,100))
# int_1^y log(v)/(1+v)dv=sum b_k x^(k+1)/(k+1), x=(y-1)/y.
# Positive coefficients b_k, H_k the harmonic sum, b_k=(b_{k-1}+H_k)/2.
x=F(9,26)
a=b=I=F()
for i in range(1,100):
    a+=F(1,i)
    b=(a+b)/2
    I+=b*x**(i+1)/(i+1)
I+=x**101/(1-x)
price=F(10,3)*(1+I)-F('0.030438709633953')
U,V,W=[m*price for m in (m3,m4,m5)]
T=F('3.126757419')
plus=(T-U-F(3,2)*(V+W))/2
minus=(T-U-F(3,2)*V-W/2)/2
print('m3,m4,m5,cap,U,V,W',*[float(y) for y in (m3,m4,m5,price,U,V,W)])
print('I+,I-+B,W/16,arc',*[float(y) for y in (plus,minus,W/16,T-U-2*V-3*W)])
# Dyadic coordinates, hence exact even in binary; verify both linear comparisons
# and their difference on the fifteen basis tables.
from itertools import combinations_with_replacement
z=(1+1j)/2
for k,l in combinations_with_replacement(range(1,6),2):
    def e(i,j): return int(k==i and l==j)+int(k==j and l==i)
    def row(i): return int(k==i)+int(l==i)
    P,G,D,E=row(1),row(3),row(4),row(5)
    B=e(1,1)
    p=2*(z**(k+l)).imag
    q=2*((z-1)**(k+l)).imag
    assert 2*p>=P-G-1.5*(D+E)
    assert 2*(q+B)>=P-G-1.5*D-.5*E
    assert p-q==B-.5*(e(1,5)+e(2,4))-.25*e(3,3)+e(5,5)/16
assert price<F('3.474449068')
assert plus>F('.26025728') and minus>F('.26124608')
assert W/16<F('.000123599') and T-U-2*V-3*W>F('.40378999')

