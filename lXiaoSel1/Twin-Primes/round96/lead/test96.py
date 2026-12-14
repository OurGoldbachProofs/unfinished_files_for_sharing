"""Test swapped axes R96."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"round95/lead"))
from overlap95 import *
base=int((F(10,3)-F(65011441946548,D)-K)*D)
M=np.zeros(R,dtype=np.int64)
for i in range(idx(278),idx(309)):
    t=row3[i*1000//R-279] if i>=idx(279) else 83944610933623
    M[i]=max(0,14699938849160+t+row4[(i*2000//R)//5-111]-65011441946548-base)
v=np.zeros(R,dtype=np.int64)
for i in range(idx(206),R//3):
    v[i]=max(PRICE[i*1000//R-206],strip(i))
unit=float(K)
x=np.arange(R)/R
w=np.where(x<.25,4*x*x-8*(x-.228)**2,0)
C=np.zeros(12)
for i in range(idx(206),R//3):
    j=np.arange(i+2,(R-i-3)//2+1,dtype=np.int64)
    k=R-i-j
    dy=1/R
    y=j/R
    z=k/R
    W=8*x[i]*y-2*np.maximum(1-2*z,0)**2
    wt=R/((i+1)*(j+1)*k)
    d=np.maximum(np.minimum(5*(R-j-1),2*R+3*j),np.minimum(5*(R-k),2*R+3*(k-2)))
    d=d*1000//(5*R)
    alt=np.maximum(old[d]-base,0)/D
    orig=np.maximum((np.maximum(M[i],M[j])+v[i])/D,alt*(i>=idx(210)))
    gain0=.00075
    new0=np.maximum(np.maximum(np.maximum(M[i],M[j])/D,gain0)+np.maximum(v[i],v[j])/D,alt)
    dstar=np.minimum(1-y-dy,.4+.6*y)
    alt1=np.where((y>=.375),unit-2/dstar,np.where(y<1/3,alt, np.maximum(alt,0)))
    # R28 old at y≤.375, chosen z second large-axis. Mark v_j discounts only for y≤1/3.
    b1=np.where(y>=.375,alt1,np.maximum(alt1,np.maximum(M[j]/D,gain0)+v[j]/D))
    b2=np.maximum(alt,gain0+v[i]/D) # y<.25 ⇒ p_i=SW, p_j marked.
    Worst=(new0-b1)*w[i]+(new0-b2)*w[j]
    lost=(orig-b1)*w[i]
    gain=W*(new0-orig)
    prior=(W*orig)
    bills=np.stack([prior,gain,Worst,lost, np.maximum(Worst,0),np.maximum(lost,0), (w[i]+w[j])*new0, W*(alt*(i<idx(210))), W*np.maximum(alt-(np.maximum(M[i],M[j])+v[i])/D,0)*(i<idx(210)), np.maximum(0,.375-y)*0, np.maximum(0,alt1)*0, np.maximum(0,alt1)*0],axis=1)
    C+=wt@bills
print("prices",C)
