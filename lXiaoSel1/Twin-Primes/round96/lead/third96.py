"""R96b. Fixed p and fixed (p,z) receipts by discrete harmonic aggregation.
No floats in certificates. Python 3, numpy, assertions enabled.
"""
import numpy as np
from fractions import Fraction as F
import hashlib,sys
assert __debug__
A=10**6
B=10**10
M=6000
AL=F('0.568')
STOPS=[30,32,34,36,40]
ROWS=list(range(206,226))
def grid(M):
    # k = z-floor, m=i+j is the sum of q,r floor indices.
    # upper triangular endpoints, step 1/M. M is a multiple of 60.
    assert 1200<=M<=6000 and M%60==0
    k,m=np.meshgrid(np.arange(M//15,3*M//20,dtype=np.int64),
                    np.arange(M//4,2*M//3,dtype=np.int64),indexing='ij')
    W=M-m-k
    take=(W<4*k)&(m>=2*k+3)
    k,m,W=k[take],m[take],W[take]
    H=np.zeros(M+1,dtype=np.int64)
    H[1:]=np.cumsum(B//np.arange(1,M+1,dtype=np.int64))
    return k,m,W,H

def receipts(M):
    k,m,W,H=grid(M)
    total={}
    digest=hashlib.sha256()
    for ell in ROWS:
        v=ell+1 # upper endpoint in 1/1000
        # gain g = min(T/2, 2e-1.5T), e=(.25-v)/d.
        G=np.minimum(k//2, (8*M*(250-v)-3*(k+1)*(1000-v))//(2*(1000-v)))
        E=np.minimum(4*k,W-3+G)
        # alpha = j maximum for r, ensure q+2r+z < d+dG/M
        hi=np.minimum((m-1)//2, M+G-m-k-5)
        OK=(hi>k)&(G>3)&(E>2*(k+1))&(E>W)
        assert ((k[OK]>=M//15)&(E[OK]<=4*k[OK])).all()
        reg=OK&(W-3>2*(k+1))
        omit=OK&(W<2*k)
        P=np.zeros_like(k)
        Y=np.zeros_like(k)
        w,t,e=W[reg],k[reg],E[reg]
        # c >= e/(e-t) - 2a - 2a^3/(3*(1-a^2)), a=1-2t/e
        c=(6*t*e**2-12*t*(e-2*t)*(e-t)-(e-2*t)**3)*A//(6*e*t*(e-t))
        assert ((0<c)&(c<=2*A)).all()
        P[reg]=(4*M*(e-w)*c)//(w*e)
        w,t,e=W[omit],k[omit],E[omit]
        Y[omit]=(8*M*(e-2*(t+1))*A)//(e*e)
        assert P.max()<32*A and Y.max()<32*A
        for s in STOPS:
            # lower j satisfies j>k, i+1<=M/(s/10)
            lo=np.maximum(k+1,m+1-10*M//s)
            sums=[]
            for price in (P,Y):
                idx=(lo<=hi)&(price>0)
                l,h,a,b=lo[idx],hi[idx],m[idx],k[idx]
                npts=int((h-l+1).sum())
                harm=H[h+1]-H[l]+H[a-l+1]-H[a-h]
                assert ((harm>0)&(harm<4*B)).all()
                # Aggregation per (ell,k) at scale AB; all prices are lower.
                sub=(price[idx]*harm)//(a+2)
                vals=np.zeros(M+1,dtype=np.int64)
                np.add.at(vals,b,sub)
                digest.update(vals.astype('<i8').tobytes())
                lower=int((vals[1:]//np.arange(2,M+2,dtype=np.int64)).sum())
                sums.append((lower,npts))
            total[ell,s]=sums
            if '--table' in sys.argv:
                print('v s10 P Y',ell,s,sums)
    digest=digest.hexdigest()
    print('M',M,'checksum',digest)
    for s in STOPS:
        totals=[]
        for pos in (0,1):
            a=b=c=0;cnt=0
            for ell in ROWS:
                x,y=F(ell,1000),F(ell+1,1000)
                l,npts=total[ell,s][pos];cnt+=npts
                h=F(l,A*B)
                a+=h*(y-x)/(y*(1-y))
                b+=4*AL*h*max(0,min(y,F(71,321))-x)
                c+=h
            print(s,pos,cnt,'first sum',c,'mass>=',float(a),'fee>=',float(b))
            totals.append((a,b))
        credit=sum(t[1] for t in totals)
        print('total fee>=',float(credit),'new all fee<=',float(F('.028188554048133')-credit))
        if M==6000 and s==30:
            assert digest=='540e3f05e69c41e38223ad913a38e95af73116ce0857a0ce71f93813af537a15'
            p,y=totals[0][0],totals[1][0]
            assert p>F('.00109737886') and y>F('.0000005602597')
            assert credit>F('.000412573503319')
            new=F('.028188554048133')-credit
            assert new<F('.027775980544814')
            print('n incidences lower',float(y/480))
            assert y/480>F('.000000001167')
            for base in (F('3.85059995'),F('3.80391223')):
                for cap in (F('.66913022357346'),F('.66885842356613')):
                    print('all', (base-F('.371881891')-cap-new)*10**8//1)
    return total
if __name__=='__main__':receipts(1200 if '--short' in sys.argv else M)
