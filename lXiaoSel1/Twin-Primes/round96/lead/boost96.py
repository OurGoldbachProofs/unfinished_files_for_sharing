"""R96d. Extra third entries using two complementary slots.
Only K codes disjoint from the directed R96b cells, stop 3."""
from pathlib import Path
import hashlib,sys
from fractions import Fraction as F
assert __debug__
assert hashlib.sha256(Path(__file__).with_name('third96.py').read_bytes()).hexdigest().startswith('c6577243')
from third96 import np,grid,A,B,AL,ROWS,M
def boost(M=M):
    k,m,W,H=grid(M)
    digest=hashlib.sha256()
    bills={}
    for ell in ROWS:
        v=ell+1
        G=np.minimum(k//2,(8*M*(250-v)-3*(k+1)*(1000-v))//(2*(1000-v)))
        lo=np.maximum(np.maximum(k+1,m+1-M//3),M+G-m-k-4)
        hi=(m-1)//2
        G2=np.minimum(((1000-v)*m-2*v*M)//(2*(1000-v)),M-(3*(m+2)+1)//2)
        E=np.minimum(4*k,W-3+np.minimum(G,G2))
        mask=(hi>=lo)&(G2>3)&(G>3)&(E>2*(k+1))&(E>W)&(3*m>M)
        q=lo[mask]; h=hi[mask]; t=k[mask]; w=W[mask];e=E[mask];a=m[mask]
        harm=H[h+1]-H[q]+H[a-q+1]-H[a-h]
        assert ((0<harm)&(harm<4*B)).all()
        prices=[]
        for sel in (w-3>2*(t+1),w<2*t):
            idx=t[sel];v=e[sel];u=w[sel]
            if len(prices)==0:
                c=(6*idx*v**2-12*idx*(v-2*idx)*(v-idx)-(v-2*idx)**3)*A//(6*v*idx*(v-idx))
                assert ((0<c)&(c<=2*A)).all()
                fee=(4*M*(v-u)*c)//(u*v)
            else:
                fee=8*M*(v-2*(idx+1))*A//(v*v)
            assert ((fee>=0)&(fee<32*A)).all()
            vals=np.zeros(M+1,dtype=np.int64)
            np.add.at(vals,idx,(fee*harm[sel])//(a[sel]+2))
            digest.update(vals.astype('<i8').tobytes())
            entry=int((vals[1:]//np.arange(2,M+2,dtype=np.int64)).sum())
            count=int((h[sel]-q[sel]+1).sum())
            prices.append((count,entry))
        bills[ell]=prices
        if '--table' in sys.argv:print('extra',ell,prices)
    print(M,digest.hexdigest())
    costs=[]
    for pos in (0,1):
        cnt=mass=dm=fee=0
        for t in ROWS:
            num,val=bills[t][pos];cnt+=num
            y=F(val,A*B)
            a,b=F(t,1000),F(t+1,1000)
            mass+=y*(b-a)/(b*(1-b))
            dm+=y*4*a*(b-a)/(1-a)
            fee+=y*4*AL*max(0,min(b,F(71,321))-a)
        print('part',pos,'cells',cnt,'mass',float(mass),'dm',float(dm),'all paid',float(fee))
        costs.append([mass,dm,fee])
    if M==6000:
        assert digest.hexdigest()=='adf7e205808f2f00545563a25459ae043f7f967177a02abab99df70c88afd321'
        assert tuple(sum(r[pos][0] for r in bills.values()) for pos in (0,1))==(63795967,4995946)
        assert costs[1][0]>F('.00001243572096') and costs[0][0]>F('.00014837059993')
        assert sum(c[1] for c in costs)>F('.00002873993125')
    return bills,[sum(x) for x in zip(*costs)]
if __name__=='__main__':boost(1200 if '--short' in sys.argv else M)
