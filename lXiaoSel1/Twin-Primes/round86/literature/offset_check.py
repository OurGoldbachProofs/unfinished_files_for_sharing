"""R86 independent rational replay of the offset second moment by subgroup averaging.
No Jacobi, discrete character Fourier table, large prime certificate or external code.
"""
from contextlib import redirect_stdout
import io,runpy
from pathlib import Path
from fractions import Fraction
with redirect_stdout(io.StringIO()):
    data=runpy.run_path(str(Path(__file__).with_name('slanted_row.py')))
A,C,p,powers=(data[k] for k in ('a','b','p','powers'))
norms=sum(x*x for x in A)*sum(y*y for y in C)
W=powers(64)
for h in (2,-2):
    for a,b,d in ((1,-1,1),(1,-1,16),(1,-1,64),(2,3,64),(1,1,64)):
        Z=powers(d)
        squares=0
        for z in Z:
            slope=pow(z,a-b,p)
            def S(w):
                shift=-h*pow(z,-b,p)*pow(w,-1,p)
                return sum(A[x]*C[(slope*x+shift)%p] for x in range(1,p))
            v=len(W)*S(1)-sum(S(w) for w in W)
            squares+=v*v
        result=Fraction(squares,len(Z)*len(W)**2*norms)
        print(h,a,b,d,result)
        if (a,b,d)==(1,-1,1):assert result==Fraction(436364952224897,135236618484645888)

