"""Outward-rounded recurrence for f,F and Buchstab; all arithmetic integer/rational."""
from fractions import Fraction
import json
Q=1000  # denominator for t
B=10**14 # fixed precision
Z=32*Q
loA=[2*B]*(Z+1); hiA=loA.copy()
loH=[0]*(Z+1);hiH=loH.copy()
loW=[B]*(Z+1);hiW=loW.copy()

def step(i,l,u,lprev,uprev):
    j=i-Q
    return lprev+l[j-1]//j, uprev+(u[j]+j-2)//(j-1)

for i in range(2*Q+1,Z+1):
    loH[i],hiH[i]=step(i,loA,hiA,loH[i-1],hiH[i-1])
    loW[i],hiW[i]=step(i,loW,hiW,loW[i-1],hiW[i-1])
    if i>3*Q:
        loA[i],hiA[i]=step(i,loH,hiH,loA[i-1],hiA[i-1])
theta=Fraction(499,1000)
s1=int(theta*8*Q);s0=int(theta*32*Q)
L=Fraction(loH[s1],B)/theta
U0=Fraction(hiA[s0],B)/theta
U=U0-L
C=Fraction(hiW[8*Q],B)-1
D=Fraction(loW[32*Q]-hiW[8*Q],B)
margin=L/C-U/D
print(json.dumps({k:[str(x),float(x)] for k,x in dict(L=L,U_outer=U0,U_annulus=U,
    C_mass_upper=C,D_mass_lower=D,margin_lower=margin).items()},indent=2))

