"""R85 pointwise and one-sided finite certificates. Exact rationals only."""
from fractions import Fraction as F
from itertools import product
assert __debug__
def roots(k,n=8):
    # Expand (2+z^j+z^-j)z^(jk)/(2n) by orthogonality.
    return F(sum(1 for t in (0,0,-1,1) if (k+t)%n==0),2)
assert [roots(i) for i in range(7)]==[1,F(1,2)]+[0]*5
assert [roots(i,12) for i in range(11)]==[1,F(1,2)]+[0]*9
for i,j,k,b in product(range(7),repeat=4):
    if 161*i+206*j+460*k+170*b>1000 or 170*i+460*j+2000*k+206*b<=1000:continue
    if k>=2:assert i+j+b==0 and k==2
    assert i+j+2*b<=10
    assert roots(i+j+2*b,12)==(0 if b>0 else roots(i+j))
assert roots(2,12)==0 # optional high-square mark
# leading minors of the complex moment matrix.
d0,d1=F(1),F(1)
for n in range(2,12):
    d0,d1=d1,d1-d0/4
    assert d1==F(n+1,2**n)
    if n in (7,11):print(n,d1)
def mul(a,b):
    x,y=a
    z,w=b
    return x*z-y*w,x*w+y*z
a=(-F(3,8),F(7,8))
b=(-F(1,16),F(9,16))
assert all(sum(x*x for x in v)<1 and sum(v)==F(1,2) for v in (a,b))
rows={}
for i,j,k in product(range(7),repeat=3):
    d=i+j+k
    # L, M, high, respective exponent lower and safe upper endpoints.
    if d<1 or d>6 or 161*i+206*j+460*k>1000 or 170*i+460*j+2000*k<=1000: continue
    C=(1,-1)
    for z in i*[a]+j*[b]:C=mul(C,z)
    value=(-1)**d*C[0]
    target=(-1)**d*roots(i+j)
    assert value>=target
    if d<=2:assert value==target
    else:assert value>0==target
    rows[i,j,k]=value
assert len(rows)==19 and min(x for t,x in rows.items() if sum(t)>=3)==F(281,32768)
print('complete list of feasible or conservatively retained shapes:')
for ijk,v in sorted(rows.items(), key=lambda p:sum(p[0])):print(ijk,v)
assert F('.7143990529')-F('.212635489863')-F('.50175')>F('1.5')*F('.000009')
# Lower bound for k=1 using only R27 and the (.265,.46] portion of M.
r=F(147*46,53*54)
y=(r-1)/(r+1)
f=2*sum(y**(2*j+1)/(2*j+1) for j in range(12))
assert F('.8767367')*f>F('.753')
assert F('.753')>F('.623')*F('1.208') and F('1.416')**2>2
print('PASS')
