"""R97-L24. Exact certificates for fixed transition window; no primality prediction."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'long-divisors'))
import reclaim52 as ld
from itertools import combinations
tab={i:ld.floor_rough(i) for i in range(2000,3051)}
jumps={}; last=0
for i in reversed(tab):
    w=max(0,tab[i]-last)
    if w:jumps[i]=F(w,ld.DEN)
    last+=w
assert set(jumps)==set(range(2057,3049))
K=F(324331,100000); a=F(48,100); eta=F(135,1000); delta=F(1,10**12)
b0=F(2057,10000); b1=F(2499,10000)
assert b0-2*delta>F(17,100) and b1+delta<F(1,4)
assert F(18,100)*(1-b1-delta)>eta and 1-b1-delta>a
p=F(336,1000)/(1-b0+2*delta)
q=K*2*993*2*delta/eta**2
assert p-q>F(422,1000)
total=F(422,1000)*(2/(K*a))**2*sum(F(i,10000)*jumps[i]**2 for i in range(2057,2500))
print("selected, lower, upper, coefficient x 10^15 down",443,float(p),float(q),int(total*10**15))
# Model exact integer knots in units 1/10^14; inspect all outer divisors against
# a two-point smoothing and a three-micro finite difference (not a claim of genuine prime values).
P=10**14; C=P//10000; D=100
def subsets(v):
    for i in range(len(v)+1):
        for I in combinations(v,i):yield sum(I),(-1)**i
def Dnu(micros,x):
    return sum(s*(max(x-y,0)+max(x-y-D,0)) for y,s in subsets(micros))
good=bad=live=0
def allknots(x):
    return [k for k in (x//C,x//C+1) if k in jumps or k==4800]
for i in range(2057,2500):
    for mic in ((7,17,21),(5,8,11,19)):
        r=sum(mic)
        for h in (3,26,63,107):
            q=i*C-h; u=P-q-r
            for rem in ((u,), (2210*C-2,u-2210*C+2),(2567*C+1389,u-2567*C-1389)):
                assert min(rem)>int(eta*P)
                if any(0<=b*C-x<=r+D for t in rem if t!=u for x in (t,t+q) for b in allknots(x)):
                    bad+=1;continue
                good+=1
                vals=[(b,x,s,d) for x,s in subsets((q,)+rem) for b in allknots(x)
                      if (d:=Dnu(mic,b*C-x))]
                d=Dnu(mic,h)
                assert vals==([(i,q,-1,d)] if d else [])
                live+=bool(d)
print("isolated, rejected, live",good,bad,live)
