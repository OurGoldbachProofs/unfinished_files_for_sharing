"""R85 independent replay: exact rational derivative profiles and DP in (last,sum).
Input: only the paper's sixth/seventh tree. No third-party programs, no new sieve input.
Run: py -3 -B independent-late.py   (uses local NumPy)
"""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
assert __debug__

@lru_cache(None)
def lg(x, hi=False):
    # Independent positive-series evaluation, 35 summands.
    z=(x-1)/(x+1)
    assert 0<=z<1
    v=2*sum(z**i/i for i in range(1,70,2))
    return v+(2*z**71/(71*(1-z*z)) if hi else 0)

def bracket(k,i):
    # i is the ceiling on the 1/128 ratio grid (not an array offset).
    s=F(i,128)
    if k==4 and s<=3:return 1000
    if k==5 and s<=2:return bracket(k,257)
    if k==5 and s<=4:
        return max(0,(10000*(s/(s-1)-lg(s-1,True)))//1)
    x=s-(1 if k==4 else 2)
    lower=F(8,3)*lg(x/2)+8/x-4/x**2+F(16,9)/x**3-F(29,9)
    if k==4:
        return max(0,(1000*(1+lower-s/(s-1)*lg(s-2,True)))//1)
    return max(0,(10000*(s/(s-1)-lg(s-1,True)+(s/(s-1)-(s-4)/6)*lower))//1)

profile={k:np.minimum.accumulate([bracket(k,i) for i in range(641)]) for k in [4,5]}
def dp(R):
    Q=10**13
    lower=R//8+1 # g>0 forces a>1/8; integer test forces the index itself >R/8.
    maxI=R//2
    t=np.arange(1,R//33+1,dtype=np.int64)
    credits=[0,0]
    included=[0,0]
    for start in range(R//100,R//6,8):
        J=min(start+8,R//6)
        rows={}
        # Rows use the last integer index as the dictionary key.
        for i in range(lower,maxI):
            if 2*i+J+2>=R:break
            rows[i]=np.zeros(R,dtype=np.int64)
            rows[i][i]=Q//(i+1)
        for k in range(2,6):
            bound=int(sum(int(a.max()) for a in rows.values()))
            assert bound<2**63
            summed=np.zeros(R,dtype=np.int64)
            nxt={}
            for i in range(max(rows,default=lower)-1,lower-1,-1):
                if i+1 in rows: summed+=rows[i+1]
                endpoint=R-k-(2*i+2 if k%2==0 else i+1+J)
                minimum=k*i+k*(k-1)//2
                if endpoint<=minimum:continue
                a=summed[minimum-i:endpoint-i]//(i+1)
                if a.any():
                    nxt[i]=np.zeros(R,dtype=np.int64)
                    nxt[i][minimum:endpoint]=a
            rows=nxt
            if k<4 or not rows:continue
            scale=1000 if k==4 else 10000
            labels=np.asarray(list(rows),dtype=np.int64)[:,None]
            totals=np.stack(list(rows.values()))
            for y in range(start,J):
                a=np.minimum(2*y-10*t,R-6*y-6-3*t)
                b=np.minimum(6*labels+2*y-R-7*t,6*(labels-y-1))
                volumes=np.maximum(0,np.minimum(a,b)).sum(axis=1)
                assert int(volumes.max())*sum(int(a.max()) for a in rows.values())<2**63
                # Safe NumPy int64: nonnegative entries, checked absolute cap above.
                raw=volumes@totals
                for S in np.flatnonzero(raw).tolist():
                    if k==5 and R<=S+k+3*y+3: continue
                    b=2*(R-S)-y
                    assert b>0
                    i=(64*b+y-1)//y
                    if i>640:continue
                    c=int(profile[k][i])
                    credit=10*c*int(raw[S])//(scale*(y+1)*b*b)
                    if credit:
                        credits[k-4]+=credit
                        included[k-4]+=1
    print('grid',R,'positive grouped (S,y)',included,'credits in 10^-13',credits)
    return credits

assert dp(900)==[98665548,83]
assert dp(3000)==[138763586,207]
print('PASS late DP only')

