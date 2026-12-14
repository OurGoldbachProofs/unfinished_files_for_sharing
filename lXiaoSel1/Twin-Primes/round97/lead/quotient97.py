"""Directed constants for R97c. The finite sample checks pointwise
cancellation with integer additive coordinates, not the distribution input."""
from fractions import Fraction as Q
from math import factorial, log
from hashlib import sha256
assert __debug__
c,e=Q(1,100),Q(1,50)
t=Q(1,197) # (.99/.98 - 1)/(.99/.98+1)
lo=2*sum(t**j/j for j in range(1,14,2))-c
hi=lo+2*t**15/(15*(1-t*t))
def atanhlo(t):
    return 2*sum(t**j/j for j in range(1,141,2))
# gamma <= H_100 - log 100 < log(9/5)
assert sum(Q(1,j) for j in range(1,101)) < 2*atanhlo(Q(9,11))+atanhlo(Q(2,7))
z=Q(1,10**12)
assert Q(50,factorial(23))<z
assert Q(40,factorial(18))<z
assert Q(120,factorial(24))<z
assert 8*(2*z+Q(29,100)*Q(41,10))+4*z<Q('9.52')
assert Q('.57')+Q(1,120)<Q('.58')
C0=Q('.16')-Q('70.08')*hi
C1=Q('.16')+Q('6.08')*hi
Z=Q('.08')+Q('.003040092009')+Q('.034553971768')+z-C0
A=Q('.79392356427062')-C1
assert C0>Q('.14932180') and C1<Q('.16092642')
assert Z < -Q('.03172774')
assert A>Q('.63299714') and A+Q('.0033543197')>Q('.63635146')
def i(x): return (x*10**14).__floor__()
print("1e-14 units: C lower/upper; Z upper; floors",i(C0),i(C1)+1,i(Z)+1,i(A),i(A+Q('.0033543197')))
# F on a genuine semiprime, using integer approximants to each log.
# Widen only the mesh band so that there are such p at a feasible input.
X=1<<17
s=bytearray([1])*(2*X+4)
s[0]=s[1]=0
for i0 in range(2,1<<10):
    if s[i0]:
        for j0 in range(i0*i0,len(s),i0):
            s[j0]=0
for h in (2,-2):
    cnt=0
    sha=sha256()
    for p in range(5,100):
        if not s[p]: continue
        for q in range(X//p+1,2*X//p+1):
            if not (s[q] and s[p*q+h]):continue
            x=round(10**7*log(p)); y=round(10**7*log(q));w=x+y
            f=w*w-max(w-2*x,0)**2-max(w-2*y,0)**2
            fm=y*y
            assert f*y*y==4*x*y*fm
            cnt+=1
            sha.update(("%d %d %d\n"%(p,q,f)).encode())
    assert cnt>0
    print(h,cnt,sha.hexdigest())

