"""R96-L5. Directional true product upper and fixed-cut sign accounting."""
from right_min import F,N,Q,K,ceil,fac,g0,hi,ix,costs as previous,finish
from hashlib import sha256
from pathlib import Path
assert sha256(Path(__file__).with_name('right_min.py').read_bytes()).hexdigest().startswith('4c779399')
UVAL=list(range(14,41))+[45,50,55,60,65,70,75,80,90,100]
NEG=[134878270672,150169993982,164528024576,178085074814,190945853192,202208172145,212660581811,223894502233,232940254321,241377080758,249259897150,258333826459,265251613777,272506927779,278618954842,284377844245,289812295152,296833364654,301693846035,306299978138,310670752034,316719300665,320669378854,324431111058,328017426759,331440123395,334709984231,351595761423,365666065074,377944480616,387940735337,397066120097,405418407705,411789065577,418474458815,429018554271,437742031442]
negative={v:F(z,10**12) for v,z in zip(UVAL,NEG,strict=True)}
assert K*F('.562')<F('1.824')
assert F('.5615')+F(2,fac(7))<F('.562')
# gamma > H_t-log(t)-1/(2t); use the atanh series on 2 and 5/4
from right_min import loglo
gg=sum(F(1,i) for i in range(1,10001))-4*(3*loglo(F(2))+loglo(F('1.25'))+F(12,3**161))-F(1,20000)
assert F('.576')<gg and sum(gg**i/fac(i) for i in range(9))*F('.5615')>1
# tangent bound log(1/.57) at 1/.57 to show omega<=.57 on [2,3]
assert loglo(F(100,57))+F(3,3**161)<F('.57')
g=[min(912*Q//1000,t) for t in g0]
# Weighted sign price N(v) at u>=1: Buchstab and opposite sign of Dickman derivative.
# h is the grid index of u. Bound omega by the indicated integral estimates.
def pair(h):
    j=min(h//N,7)
    a=(1000,1000,570,566,566,566,566,562)[j]
    v=-(-(1000*hi[min(h-N,16*N)]*N)//(Q*h))
    return ((1000*N+h-1)//h if j==1 else a,v)
coef={v:[pair(v*N//2-i-1) for i in range(min(14*N,(v-2)*N//2))] for v in UVAL}
def price(v,X,mode):
    U=F(v,2); a=1/U/2
    assert X>F(1,v+1) and U>=7
    if mode=='II':
        delta=F('.0333')
        assert 16*delta+91*max(2*delta,X)<F('12.5') and delta<F(1,30)
    else:
        k=19 if mode=='M' else 17
        delta=min(F(1,2*k+4),(F('.5')-5*X)/7,(F('.5')-X)/k)-F('.00001')
        w=max(X,2*delta)
        assert 7*delta+5*w<F('.5') and k*delta+w<F('.5') and delta>0
    D=(delta-X/2)/(a*(1-X))
    assert D>-1
    d=D*N//1
    atom=U**2*g0[min(16*N,(min(U,U+D))*N//1)]/Q
    T=0
    for i,(w,r) in enumerate(coef[v]):
        j=max(0,min(16*N,2*i,i+d))
        G=g[j]; O=min(G,62*Q//1000)
        T+=(i+1)**2*(w*G+r*O)
    signed=4-8*a+4*a*F('.562')*F(3,fac(U//1))
    signed+=8*a*(atom+F(T,2000*N**3*Q)+F(22,fac(12)))
    return signed+negative[v]

def costs(mode):
    vals=previous(mode)
    for i in range(1,len(vals)):
        u=F(i,1000); X=F(i+1,1000)
        valid=[v for v in UVAL if u>=F(1,v+1)]
        for v in valid[:2]:
            vals[i]=min(vals[i],ceil(price(v,X,mode)*10**6))
    return vals
def finite():
    # Stress-test the signed substitution at 7 <= V/2, on prime outputs.
    from math import isqrt,log
    X=1<<18
    f=list(range(2*X+5))
    for i in range(2,isqrt(len(f)-1)+1):
        if f[i]==i:
            for j in range(i*i,len(f),i):f[j]=min(f[j],i)
    for h in [-2,2]:
        rows=even=odd=0
        for p in (5,7,11,13,17):
            for m in range(X//p+1,2*X//p+1):
                if f[m*p+h]!=p*m+h or f[m]**14*p<=X:continue
                ds=[(1,1)];mm=m
                while mm>1:
                    l=f[mm];ds+=[(l*d,-a) for d,a in ds]
                    while mm%l==0:mm//=l
                rows+=1
                for d,s in ds:
                    if d*d>m or d==1:continue
                    if s<0:odd+=1;continue
                    even+=1
                    assert f[d]*f[d]<=d and f[d]**4<=m and f[m//d]**14*p>X
        print('actual',h,rows,even,odd)
if __name__=='__main__':
    finite()
    for mo in ['M','I','II']:
        z=costs(mo); print(mo,z)
        finish(mo,z)
