"""Exact rational upper for the dimensionless ninth-order test."""
from fractions import Fraction as F
from math import factorial,comb
assert __debug__
def minimum(N):
 y=F(1004,1109);K=9
 M=[[F(0)]*N for _ in range(N)]
 for j in range(1,K+1):
    c=F(2*comb(K,j),factorial(j-1)*factorial(j+2))*y**(-j)
    # -df / d(v/y) = (1-v/y)^(K+i), i from 0 through N-1
    V=[]
    for s in range(2*N-1):
        m=2*K+2+s-2*j
        V.append(sum(comb(j+2,r)*(-y)**r*F(factorial(j+r-1)*factorial(m),factorial(m+j+r)) for r in range(j+3)))
    d=[factorial(K+i)//factorial(K+i-j+1) for i in range(N)]
    for i in range(N):
        for k in range(N):M[i][k]+=c*V[i+k]*d[i]*d[k]
 rhs=[F(1,K+i+1) for i in range(N)]
 # Exact Schur complement against the integral constraint.
 z=F(0)
 for i in range(N):
    p=M[i][i];assert p>0
    z+=rhs[i]**2/p
    for j in range(i+1,N):
        v=M[j][i]/p;rhs[j]-=v*rhs[i]
        for k in range(i+1,j+1):M[j][k]-=v*M[k][i]
 return 1/z
if __name__=='__main__':
    print('upper in 1e-12',-(-minimum(48)*10**12//1))
