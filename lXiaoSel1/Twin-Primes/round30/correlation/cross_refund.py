"""R30b: positive crossing of the true first failures B with C of the half-price gate.
All accepted cells, including the signs in the guards, use integer arithmetic."""
import numpy as np
from fractions import Fraction as F
assert __debug__
S=10**9;A=10**14
def charge(N,indices,d):
    """Per unit input mass. Indices lower cell edges, d lower in 1/(10N)."""
    t=sum(indices)
    gap=d-10*(t+2*indices[-1]+len(indices)+2)
    ok=gap>0
    if not ok.any():return 0,0
    D=d[ok]-10*t[ok]
    den=np.prod(np.stack([i[ok]+1 for i in indices]),axis=0)
    assert D.min()>0 and den.min()>0 and N<=6000
    g=gap[ok]
    assert 40*N*S*int(g.max())<2**62
    tmp=40*N*S*g//(D*D)
    assert int(tmp.max())*(A//S)<2**62
    c=tmp*(A//S)//den
    assert len(c)*int(c.max())<2**62
    return int(c.sum()),len(c)

def pairs(N=6000):
    assert N%1000==0
    q,p=np.meshgrid(np.arange(N//7,265*N//1000,dtype=np.int64),
                    np.arange(N//10,N//6,dtype=np.int64))
    ok=(7*q>N)&(p+1<=q)&(6*p>np.minimum(N-q,2*N-5*q))&(8*(q+3*p+4)<5*N)
    q,p=q[ok],p[ok]
    n=acc=0
    for u in range(144*N//1000,265*N//1000):
        best=np.zeros_like(q)
        for a,b in ((q,p),(p,q)):
            # z=a; put b in x or y. Two free bins x,y.
            d=np.minimum(10*(N-u-a-2),4*N+6*(u+a))
            ok=(b+1<u)|(10*(u+q+p+3)<d)
            best=np.maximum(best,np.where(ok,d,0))
            # x=a, y=b. Free bins y,z.
            ok=(a+1<u)&(4*(b+1)<N)
            best=np.maximum(best,np.where(ok,25*N//4+10*(a-u-1),0))
        piece,num=charge(N,(q,p),best)
        acc+=558*piece//(530*(u+1))
        n+=num
    print("pairs, rows, units",len(q),n,acc,acc/A)
    return F(acc,A)
def labels(N):
    a=np.arange(N//20,N//7+1,dtype=np.int64)
    i,j,k=np.nonzero((a[:,None,None]>a[None,:,None])&(a[None,:,None]>a[None,None,:]))
    v,w,r=a[i],a[j],a[k]
    def hi(t,j):return np.minimum(5*N//4,np.minimum(N+t+j,2*N-3*t))
    for q in range(N//12,265*N//1000):
        base=np.maximum((8*N+6)//7,hi(q,1))
        yes=(v+1<=q)&(6*(v+1)<np.maximum(8*N//7-2*(q+1),np.minimum(N-q-1,2*N-5*(q+1))))
        yes&=(2*(q+v+w+3*r)>base)&(8*(q+v+w+3*r+6)<5*N)
        p,h,s=v[yes],w[yes],r[yes]
        if not len(p):continue
        old=np.maximum(base,np.maximum(hi(q+p,2),hi(q+h,2)))
        old=np.maximum(old,np.where(2*(2*q+p+h)<hi(p+h,2),hi(p+h,2),0))
        for t,j in [(q+s,2),(q+p+s,3),(q+h+s,3),(p+h+s,3)]:
            old=np.maximum(old,hi(t,j))
        ok=old<2*(q+p+h+3*s)
        if ok.any(): yield np.vstack([p[ok]*0+q,p[ok],h[ok],s[ok]])

def fourth(N=1000):
    assert N%1000==0
    q,p,r,s=np.hstack(list(labels(N)))
    # Always freeze slot z as a nonempty subset of p,r,s, y=q.
    paid=val=0
    for u in range(144*N//1000,265*N//1000,3):
        U=min(u+3,265*N//1000)
        best=np.zeros_like(q)
        for z,w in ((p,1),(r,1),(s,1),(p+r,2),(p+s,2),(r+s,2),(p+r+s,3)):
            d=np.minimum(10*(N-U-z-w),4*N+6*(u+z))
            ok=(p+r+s-z+3-w<u)&(10*(U+q+1+z+w)<d)
            best=np.maximum(best,np.where(ok,d,0))
        piece,num=charge(N,(q,p,r,s),best)
        val+=558*(U-u)*piece//(530*U)
        paid+=num
    print("four, rows, units",len(q),paid,val,val/A)
    return F(val,A)
if __name__=='__main__':
    c2=pairs()
    c4=fourth()
    bound=F('5.746222')-c2-c4
    q=(bound-F('.08789716'))/2
    print('both, N, Q, sign',*[float(n) for n in (c2+c4,bound,q,F('.73654')*q)])

    assert bound<F('5.737288') and q<F('2.824696') and F('.73654')*q<F('2.080501')
