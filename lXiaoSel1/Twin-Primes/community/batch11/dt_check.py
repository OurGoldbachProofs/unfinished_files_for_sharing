"""Finite DT diagnostic: powers are exact. Python 3.10+, no external package."""
from math import isqrt
from fractions import Fraction
def iroot(x,k):
 u=1
 while u**k<=x:u*=2
 v=u//2
 while u-v>1:
  m=(u+v)//2
  if m**k<=x:v=m
  else:u=m
 assert v**k<=x<u**k
 return v
def table(x):
 a,b=iroot(x,22),iroot(x,12)
 maxn=2*x+2
 # composite-only flags on X+1 to 2X+2
 isp=bytearray(b'\x01')*(maxn+1)
 isp[0:2]=bytes(2)
 for p in range(2,isqrt(maxn)+1):
  if isp[p]:
   isp[p*p::p]=bytes(1+(maxn-p*p)//p)
 colour=bytearray((1-z) for z in isp[x+1:])
 # 1=high, 2=low, 0=not retained
 for p in range(b,1,-1):
  if isp[p]:
   j=(-x-1)%p
   colour[j::p]=bytes([int(p>a)*2])*(1+(x+1-j)//p)
 cells=[0]*9
 for i in range(x):
  c,d=colour[i],colour[i+2]
  if c and d:cells[c*3+d]+=1
 h,q,r,w=cells[4],cells[5],cells[7],cells[8]
 g=Fraction(h,h+q)-Fraction(r,r+w) if (h+q)*(r+w) else Fraction(0)
 if (h+q)*(r+w):assert g==Fraction(h*w-q*r,(h+q)*(r+w))
 if x<=100000:
  def direct(n):
   for t in range(2,isqrt(n)+1):
    if n%t==0:
     return 0 if t**22<=x else 2 if t**12<=x else 1
   return 0
  assert all(direct(x+1+i)==v for i,v in enumerate(colour))
 if a==2 and b in (3,4):
  assert w==0 and g<=0
 print('X',x,'cuts',a,b,'HH HL LH LL',h,q,r,w,'G',g)
for x in (2,3,4095,4096,4097,100000,2**22-1,2**22):table(x)
