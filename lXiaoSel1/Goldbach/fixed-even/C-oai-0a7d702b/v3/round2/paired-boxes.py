"""Positive fivefold box gain. Integers only. NumPy is used for vectorized integer arithmetic."""
from fractions import Fraction as F
import numpy as np

def boxes(v,step):
    # All coordinates in units 1/M. First four in equal subintervals, fifth by subtraction.
    M=100000
    a=(M-5*v)//step
    # For a pair whose endpoints in integer units are b,c, use
    # 2/(min(1-c/M,57/160+.6*b/M)) without logarithmic loss.
    mask=10**6
    def price(b,c):
        if 37000<=b<=c<=43000:
            W=min(160*(M-c),57*M+96*b)
            return max(0,3443000-(2*160*M*mask+W-1)//W)
        return 0
    first=np.array([price(2*v+step*w,2*v+step*(w+2)) for w in range(2*a+1)],dtype=np.int64)
    # Pair with fifth coordinate is one minus the sum of the other three.
    last=np.array([price(M-3*v-step*(w+3),M-3*v-step*w) for w in range(3*a+1)],dtype=np.int64)
    # Per sorted box denominator 24, compensate equal bins.
    total=cnt=hits=0
    assert 24*mask*(a+1)**4<2**63
    grid=np.arange(a//2+1,dtype=np.int64)
    k0,j0=np.triu_indices(len(grid))
    good=(k0+2*j0+5<=a)
    kk=k0[good].astype(np.int64)
    ll=j0[good].astype(np.int64)
    for i in range(a//5+1):
        for j in range(i,(a-i)//4+1):
            # smallest possible sum of the first three must exceed 1/2.
            cond=(kk>=j)&(i+j+kk+2*ll+5<=a)&(3*v+step*(i+j+kk)>M//2)
            z=kk[cond]
            if len(z)==0: continue
            l=ll[cond]
            cost=np.maximum(first[i+j],first[i+z])
            for c in [first[j+z],first[i+l],first[j+l],first[z+l],
                      last[i+j+z],last[i+j+l],last[i+z+l],last[j+z+l]]:
                np.maximum(cost,c,out=cost)
            den=(1+int(i==j))*(1+(z==i).astype(np.int64)+(z==j))*(1+(l==i).astype(np.int64)+(l==j)+(l==z))
            total+=int(np.sum(cost*(24//den)))
            cnt+=int(np.sum(24//den))
            hits+=int(np.sum((cost>0)*(24//den)))
    return total,cnt,hits,F(6*3125*step**4*total,24*M**4*mask)

if __name__=="__main__":
    for v in (14975,14970,14965):
        st=75
        row=boxes(v,st)
        print(v,st,row[:3],"gain_floor",row[-1]*10**15//1)
