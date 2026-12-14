"""Exact rational receipts for R97r-O; no finite claim about shifted primes."""
from fractions import Fraction as F
assert __debug__
K=F('3.243310')
rlo,rhi=F('.89988'),F('.89990')
a=(K-2*rhi)/2
b=2*rlo
b0=F('.265')
m=F('.6094')

def polynomial(n):
    c=[F(1)]
    for i in range(n): c.append(c[-1]*(i*(i+1)+b/a)/((i+1)*(i+2)))
    assert min(c)>0
    w=[F(0)]*(n+2)
    for i,y in enumerate(c):
        w[i+1]+=b*y+a*i*(i+1)*y
        w[i]-=a*i*(i+1)*y
    assert all(x==0 for x in w[:-1]) and w[-1]==(b+a*n*(n+1))*c[-1]
    s=sum(y/2**(i+1) for i,y in enumerate(c))
    d=sum(y*(i+1)/2**i for i,y in enumerate(c))
    return 1-rhi-2*a+a*d/s

C=polynomial(30)
assert F("1.23479388535")<C<F("1.23479388536")
assert C-m>F(".62539388")
def pair(v):
    t=(10**14*v).__floor__()
    return "["+str(t)+","+str(t+1)+"]e-14"
print("coefficient, universal gap",pair(C),pair(C-m))
sample=0
for w,v in [(467,590),(468,590),(470,588),(480,577),(490,566),(499,556),(500,555),(500,530)]:
    u,c=F(w,1000),F(v,1000)
    slope=(1-c)/(u-b0)
    D=F('.303')-b0
    z=c+slope*D
    N=(c*c/b0+slope*(1-c))/2-1
    assert 0<z<1 and N>=0
    sigma=m*z*z-K/(b0*(1-b0))*(c*slope*D*D+F(2,3)*slope*slope*D**3)-K*N
    lower=C-K*N
    assert lower-sigma>C-m
    if w==480:
        assert lower>F("1.09")
        print("a=.480 lower model U and true-test target",pair(lower),pair(sigma))
    sample+=1
# No extra factor 1/2 in the sorted reciprocal pair density.
x=1-2*b0
loglo=2*sum(x**j/j for j in range(1,41,2))
assert (1+rlo)*loglo>F('1.9')
print("two-slope samples; two-factor lower",sample,pair((1+rlo)*loglo))
for i in range(1,501):
    A=F(i,1000)
    N=1/(2*A)-1
    assert 1/A-2*K*N==2*K-(K-1)/A
    assert 1/A-2*(1+rhi)*N>=2*K-(K-1)/A
assert 1/(F('.5'))-2*(1+rhi)*0==2
print("centered samples",500)
