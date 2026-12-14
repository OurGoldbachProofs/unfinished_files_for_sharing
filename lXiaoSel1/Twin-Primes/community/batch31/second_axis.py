"""Supplement to reroute: the unmarked excess at small x can switch SW axes.
Python 3 with NumPy. Keep only the unmarked price from R96a, R28 via R72.
"""
from pathlib import Path
import hashlib,sys
from fractions import Fraction as F
import numpy as np
assert __debug__
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'round96/lead'))
for path,pin in [('round96/lead/quantile96.py','caa479fa'),('community/batch31/reroute.py','4f1d89a1')]:
    assert hashlib.sha256((root/path).read_bytes()).hexdigest().startswith(pin)
from quantile96 import R,D,Q,idx,old,base,axis,delta,shoulder
def small():
    assert (R,D,Q)==(18000,10**15,10**6)
    def mark(i):return np.where(7*i<2*R,np.minimum(26*Q//100,(4*(i+1)**2*Q+R**2-1)//(R**2)),0)
    money=0;area=0
    count=np.zeros(3,np.int64)
    sums=np.zeros(3,np.int64)
    for i in range((R+6)//7,idx(206)):
        j=np.arange(R//4,(R-i-3)//2+1,dtype=np.int64); k=R-i-j
        assert (j+1<=k-2).all()
        e=np.maximum(np.minimum(5*(R-j-1),2*R+3*j),np.minimum(5*(R-k),2*R+3*(k-2)))
        alt=np.maximum(0,old[e*1000//(5*R)]-base)
        medium=np.where(j<idx(375),np.maximum(axis[j],delta)+shoulder[j],0)
        h=np.maximum(alt,medium)
        assert h.max()<2*10**14
        mass=h*R//((i+1)*(j+1)*k)
        w=(8*i*j-2*np.maximum(2*(i+j+2)-R,0)**2)*Q//(R*R)
        w=np.maximum(w-mark(i)-mark(j),0)
        assert mass.max()<10**8 and w.max()<Q
        take=mass*w//Q
        money+=int(take.sum())
        area+=len(j)
        cols=(j>=R//3).astype(int)+(j>=idx(375)).astype(int)
        for c in range(3):
            count[c]+=np.count_nonzero(take[cols==c])
            sums[c]+=take[cols==c].sum()
    print('mesh, counts, lower prices /1e15',area,count,sums,money)
    assert area==3327912 and tuple(count)==(1207085,852000,184032)
    assert tuple(sums)==(235610526216,233977132103,132109286775)
    assert money==601696945094
    return F(money,D)

def run():
    d=small()
    for both in ['1.299636939026','1.299364754168']:
        price=F(both)-d
        print("new upper /1e12",-((-price*10**12)//1))
        for total in ['3.85059995','3.80391223','3.810736939','3.812963778','3.815389952','3.820260035']:
            print(total,'new lower, distance vs V75 ordinary in /1e8',
                  (10**8*(F(total)-price))//1,(10**8*(F(total)-price-F('2.417674126')))//1 if total!='3.85059995' else '-')
if __name__=='__main__':run()