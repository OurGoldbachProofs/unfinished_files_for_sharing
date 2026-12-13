"""Integer certificate for the sixth-root rough shell, no external packages."""
from fractions import Fraction as F
assert __debug__
def ceil(a,b):
    return (a+b-1)//b
S=10**14
N=300000
d=N//6
assert 6*d==N
def logfi(p,q):
    """floor-scale lower, atanh, 24 terms."""
    assert q<=p<=3*q
    a,b=p-q,p+q
    r=a*S//b
    v=0
    for i in range(1,48,2):
        v+=2*r//i
        r=r*a*a//(b*b)
    return v
assert F(2*S,49*2**49)*F(4,3)<1 # discarded tail bound
# At most 2 units in each of 24 powers, 1 for each term rounding.
def upper():
    M=10000
    assert 3*M%5==0
    return F(10,3)*(1+F(sum(ceil((logfi(M+i,M)+128)*M,2*M+i)
                      for i in range(1,3*M//5+1)), S*M))
def masses():
    lo=[0]*d+[S*N//(i+1) for i in range(d,N)]
    hi=[0]*d+[ceil(S*N,i) for i in range(d,N)]
    yield F(1),F(1)
    for j in range(2,6):
        l=h=0
        a=[0]*d;b=[0]*d
        for i in range(d,N):
            a.append(l//(i+1))
            l+=lo[i-d]; h+=hi[i-d]
            b.append(ceil(h,i))
        lo,hi=a,b
        yield F(l,S*N),F(h,S*N)
M=list(masses())
U=upper()
L=F(7,2)*F(logfi(17,7),S)
L1=F(7,2)*F(logfi(3,1),S)-4*F(logfi(6,5)+128,S)
c=sum(x[0] for x in M[1:])
C=sum(x[1] for x in M[1:])
print('masses',[(float(x),float(y)) for x,y in M])
print('lower/upper c, U, L, L1:',*[float(x) for x in (c,C,U,L,L1)])
for l in [L,L1]:
    print('CC target, centered debit, two-factor target, centered debit',
          *[float(x) for x in (C*U-l, c*c-C*U+l, C*U-l, c*c-6*C*M[-1][1]-C*U+l)])
assert c>F("2.3687356") and C<F("2.3687806")
assert U<F("3.545977") and L>F("3.105561") and L1>F("3.115856")
assert C*U-L<F('5.294079')
assert c*c-C*U+L>F('.31682')
assert c*c-6*C*M[-1][1]-C*U+L>F('.30439')
assert C*U-L1<F('5.283784')
assert c*c-6*C*M[-1][1]-C*U+L1>F('.31469')

