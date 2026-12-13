"""Upper and lower ordinary mass of E by the Buchstab density recurrence.
Python 3 / NumPy; all decisions use integer arithmetic. No prime-pair input."""
import numpy as np
from fractions import Fraction as F

def evaluate(N=500000):
    assert __debug__ and N%500==0
    Q=10**10
    hi=2**63-1
    assert 200*N*Q<hi
    a,b=N*77//500,N*13//50
    coord=np.arange(N,dtype=np.int64)
    def run(up):
        # index i labels (i/N,(i+1)/N). Store directed Q*densities.
        D={}
        costs=[]
        for length in range(1,7):
            T={}
            for l in range(min(2,length)+1):
                k=length-l
                if k*a+l*b>=N: continue
                start=k*a+l*b
                stop=N if l>0 else min(N,k*b)
                res=np.zeros(N,dtype=np.int64)
                if length==1:
                    res[start:stop]=N*Q
                else:
                    for pred,lo,high in (((k-1,l),a,b),((k,l-1),b,N)):
                        if pred not in D: continue
                        cs=D[pred]
                        # r=z-v ranges inside [(i-high)/N,(i+1-lo)/N].
                        # It contains [(i+1-high)/N,(i-lo)/N] always.
                        left=np.maximum(coord[start:stop]-high+(1-up),0)
                        right=coord[start:stop]-lo+up
                        res[start:stop]+=cs[right]-cs[left]
                den=coord[start:stop]+(1-up)
                assert int(res.max())<=180*N*Q
                res[start:stop]=(res[start:stop]+up*(den-1))//den
                if k>=3 and length>=4:
                    # Exact target z=1, hence no shift ambiguity in final integral.
                    sm=0
                    for pred,lo,high in (((k-1,l),a,b),((k,l-1),b,N)):
                        if pred not in D: continue
                        cs=D[pred]
                        sm+=int(cs[N-lo])-int(cs[N-high])
                    costs.append((k,l,F((k-2)*sm,2*N*Q)))
                assert 0<=int(res.min())<=int(res.max())<=90*Q
                T[k,l]=np.concatenate(([np.int64(0)],np.cumsum(res,dtype=np.int64)))
            D=T
        return costs
    down,up=run(0),run(1)
    for (k,l,v),(kk,ll,w) in zip(down,up):
        assert (k,l)==(kk,ll) and v<=w
        print(k,l,float(v),float(w))
    e0,e1=[sum(row[-1] for row in arr) for arr in (down,up)]
    print('mass',float(e0),float(e1))
    return e0,e1
if __name__=='__main__':
    e0,e1=evaluate()
    assert e0>F(".03517188172") and e1<F(".035174825")
    debt=e1*10/3-F(62808299464803,2*10**16)
    assert debt<F(".11410901")
    print("debt",float(debt))