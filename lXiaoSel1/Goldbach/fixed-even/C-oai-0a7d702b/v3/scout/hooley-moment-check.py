from itertools import product
from collections import Counter
from fractions import Fraction
p=101
I=range(47,55)
H=len(I)
assert H*H<=p and all(p%d for d in range(2,11))
linear=Counter((a+b)%p for a,b in product(I,repeat=2))
joint=Counter(((a+b)%p,(pow(a,-1,p)+pow(b,-1,p))%p) for a,b in product(I,repeat=2))
T=sum(c*c for c in linear.values())
U=sum(c*c for c in joint.values())
actual=Fraction(p*U-T,p-1)
bound=2*H**2-H+Fraction(H**2,p-1)
print('T U actual bound',T,U,actual,bound)
assert actual>bound

