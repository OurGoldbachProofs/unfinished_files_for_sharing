"""AM/L45: same least-prime-band bridge; exact directed arithmetic, no new prime estimate."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
LD = HERE.parent / 'long-divisors'
for p,sha in [
    (LD/'reclaim52.py','0375b378'), (LD/'refund65.py','2b3b2ff8'),
    (HERE/'parity-partners97.py','de2bf112'),
]:
    assert sha256(p.read_bytes()).hexdigest().startswith(sha)
sys.path.insert(0,str(LD))
from reclaim52 import floor_rough, DEN, GRID, down, up
import refund65 as form
tab={i: floor_rough(i) for i in range(2000,3051)}
form.floor_rough=tab.__getitem__ # cache exactly the same directed evaluations
_, y=form.curve()
assert GRID==10000 and tab[2060]==min(tab[2057], max(tab[i] for i in range(2060,3051)))
# N_{i/GRID} lower envelope, on exactly i>=2060.
w={}
m=0
for i in range(3050,2059,-1):
    b=max(m,tab[i])
    if b>m:
        w[i]=b-m
    m=b
assert m==tab[2060] and min(w)==2060 and max(w)==3048
assert all(0<y[i]<1 for i in w)
payment=sum(F(w_i,DEN)*y[i]**2 for i,w_i in w.items())
bf=y[max(w)]**2
cap=F('0.035072963856')
cut=payment-cap
scale=10**14
def directed(x):
    return down(scale*x),up(scale*x)
print('first/last knots; N(.206) lower at 1e11',min(w),max(w),tab[2060])
print('nonzero knots, semiprime square lower, B coefficient, sufficient threshold (1e14)',len(w),directed(payment),directed(bf),directed(cut))

# Finite diagnostic: a single dyad's exact c,d Fourier contraction,
# using a real signed a_n proxy and actual fixed-shift true-prime rows.
# It need not give, or approximate, the limiting gate.
from math import isqrt
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def least(n):return next((d for d in range(2,isqrt(n)+1) if n%d==0),n)
X=5000
Q=10
for h in (-2,2):
    rows=[(n,least(n),F((-1)**(n%5)*(n%23),17)) for n in range(X+1,2*X+1)
          if prime(n+h) and Q<least(n)<=2*Q]
    A=sum(a for n,b,a in rows)
    for q in (11,13,17,19):
        C=sum(a for n,b,a in rows if n%q==0)
        D=sum(a for n,b,a in rows if b==q)
        # c sum: q*1_{b=q}-1; d sum against conj(v_q):
        # q*(1_{q|n}-1/(q-1)), using q∤(n+h) on the true rows.
        z=sum(a*(q*(b==q)-1)*q*((n%q==0)-F(1,q-1))
              for n,b,a in rows)/F(q*(q-2))
        assert z==D+((A-D)/(q-1)-(C-D))/(q-2)
    print('finite h, actual shift-prime labels, tested q:',h,len(rows),4)

