"""R84 exact rational gate. No external executables; stored R77 / R76c prices are inputs."""
from fractions import Fraction as F
from math import factorial as fac, comb
assert __debug__
D=10**15
def log(x,upper=False):
    x=F(x)
    assert 1 <= x <= 8
    v=(x-1)/(x+1)
    return 2*sum(v**i/i for i in range(1,204,2)) + (2*v**205/(205*(1-v*v)) if upper else 0)
def layer(a,k,N=72):
    # correct for every rational 0 < a < 1/k
    A,B=a.numerator,a.denominator
    b=B-k*A; d=2*A+b; assert b>0
    W=d**(N+1)
    p=[0]*(N+1)
    for i in range(N+1):
        u=2*A*b**i*d**(N-i)
        for j in range(i+1):p[j]+=u*comb(i,j)*(-2)**j
    p=[v*fac(j) for j,v in enumerate(p)]
    q=[1]
    for _ in range(k):
        t=[0]*(len(q)+N)
        for j,x in enumerate(p):
            for i,y in enumerate(q):t[i+j]+=x*y
        q=t
    value=F(B,A)*F(b,A)**(k-1)/fac(k)*sum(F(v,fac(i+k-1)) for i,v in enumerate(q))
    return value/(W+b**(N+1))**k,value/(W-b**(N+1))**k
def show(s,val,up=False):
    f=-1 if up else 1
    d=10**14
    n=f*int(f*val*d//1)
    print(s,'<=' if up else '>=',('-' if n<0 else '')+str(abs(n)//d)+'.'+str(abs(n)%d).zfill(14))
gain=F(62838563147526+62769948281070+14855845409363+921099929154,D)
gain+=F(12096880298734,3*D)+F(15409688529763,15*D)
K=F(10,3)-F(14699938849160+52407103242165+16631354715032+6285022905990,D)
a=F('.206')
T=F(7,2)*log(3)-4*log(6*a/(1-a),True)+gain
u3=layer(a,3)[1]
u4=layer(a,4)[1]
N=T-K*(u3+u4)
ratio=F(839,161)*F(54,46)*F(17,83)*F(397,103)
mf=log(ratio,True)/2-1
assert log(ratio)/2-1>F('-.212635490')
gate=N/2-mf
if __name__=='__main__':
    for n,x,b in [('gain',gain,0),('K',K,1),('T',T,0),('m3',u3,1),('m4',u4,1),
                  ('K m3',K*u3,1),('K m4',K*u4,1),('N',N,0),('m_fprime',mf,1),
                  ('gate',gate,0),('B if .71307',F(2,3)*(gate-F('.71307')),0)]:
        show(n,x,b)
    assert T>F('2.22137936') and N>F('1.0008903')
    assert mf<F('-.2126354898') and gate>F('.7130806584')
    assert F(2,3)*(gate-F('.71307'))>F('.0000071')

