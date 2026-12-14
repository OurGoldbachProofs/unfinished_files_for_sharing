"""R96-L4. Signed small-cut prices, directed rational limits. Python 3."""
from fractions import Fraction as F
from math import factorial as fac
assert __debug__
N=2_000
Q=10**30
# lower and upper for rho(i/N), respectively
lo=[Q]*(N+1); hi=[Q]*(N+1)
h0=Q*N; l0=Q*(N-1)
for i in range(N+1,16*N+1):
    a=l0//(i-1)
    b=-(-h0//i)
    assert 0<=a<=b<=hi[-1]
    lo.append(a); hi.append(b)
    h0+=hi[i]-hi[i-N]
    l0+=lo[i]-lo[i-N+1]
def gu(i):
    if 165*i<=100*N: return Q*165//100
    return -(-N*hi[max(0,i-N)]//i)
def gl(i):
    if 165*i<=100*N: return Q*165//100
    return N*lo[max(0,i-N)]//i
def ix(t):
    n=t*N
    assert n.denominator==1
    return int(n)
def loglo(t):
    z=(t-1)/(t+1)
    assert 0<z<1
    return 2*sum(z**(2*j+1)/(2*j+1) for j in range(80))
assert (1-loglo(F(2))-3*loglo(F('1.275'))+F('.55'))/F('3.55')<F('.038')
assert (F('.566')+F('.038'))/2<=F('.302')
# log 2 < .694 (atanh remainder ratio <= 1/9)
assert loglo(F(2))+3*F(1,3)**161 < F('.694')
assert F(1)+F('.694')+F('.57')<=F('.566')*4
assert hi[ix(F('2.55'))]*1000<132*Q

assert F('.562')/(F('.249')-F(1,50))<F('2.46')
assert hi[4*N]*100 < Q

assert F('.562')/(F('.249')-F('.063'))/F('.916')<F('3.30')
assert hi[3*N]*100 < 5*Q
assert hi[2*N]*100 < 31*Q
assert (F('.566')+F('.31')/3)/2<F('.335')
# I3=4log2 - pi^2/6
assert 4*(loglo(F(2))+3*F(1,3)**161)-F('3.14159265')**2/6<F('1.127656')
K=F('3.243310')
g0=[gu(i) for i in range(16*N+1)]
def ceil(t):return -(-t//1)
def price(j,X,mode):
    a=F(j,1000)
    assert 0<a<(X-F(1,1000))/(1-X+F(1,1000)) and a<=F('.063')
    U=F(1,2)/a
    n=U//1
    assert n>=7
    if mode=='II':
        delta=F('.0333')
        assert 16*delta+91*max(2*delta,X)<F('12.5') and delta<F(1,30)
    else:
        k=19 if mode=='M' else 17
        delta=min(F(1,2*k+4),(F('.5')-5*X)/7,(F('.5')-X)/k)-F('.00001')
        w=max(X,2*delta)
        assert 7*delta+5*w<F('.5') and k*delta+w<F('.5') and delta>0
    plateau=ceil(Q*F('.281')/((F('.249')-a)*(1-X)))
    g=[min(g0[i],plateau) for i in range(N+1)] + g0[N+1:]
    D=(delta-X/2)/(a*(1-X))
    assert D>-1
    d=D*N//1
    # Integrate upward over t in [0,U-1). Extend the partly intersected cell.
    top=min(14*N,ceil((U-1)*N)); T=0; lo=0
    for u,c in [(5,284),(4,290),(F('3.55'),302),(3,335),(2,500),(0,1000)]:
        end=min(top,(U-u)*N//1)
        if end<=lo: continue
        T+=c*sum((i+1)**2*g[max(0,min(16*N,2*i,i+d))] for i in range(lo,end))
        lo=end
    assert lo==top
    atom=U**2*g[min(16*N,(min(U,U+D))*N//1)]/Q
    err=8*a*(atom+F(T,1000*N**3*Q)+F(22,fac(12)))
    baseline=4-8*a+4*a*F('.562')*F(3,fac(n))
    o=4/a/fac((U*3)//2)+1/(2*a*fac(n)*fac(U//2))
    I3drop=8*a*F('.69314718')-4*a*a-F(40,9)*a**3/(1-2*a)
    assert F('.69314718')<loglo(F(2))
    t=next(F(h,10**9) for v,h in [(50,51346047),(55,55698642),(60,59631584),
                (65,63204951),(70,66468947),(75,69465546),(80,72230015),
                (90,77177612),(100,81503353),(1000,149400042)] if v*a>=1)
    neg=K*(F('.127656')+4*a-I3drop+o)+t
    return baseline+err+neg
def costs(mode):
    stop=84 if mode=='II' else 74
    out=[]
    for i in range(stop):
        X=F(i+1,1000)
        c=price(min(63,i),X,mode) if i else F('4.563423663')
        if X<=dict(M=F(1,21),I=F(1,19),II=F(1,15))[mode]:
            c=min(c,F('4.563423663'))
        out.append(ceil(c*10**6))
    return out

def finish(mode,values):
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round95'/'literature'))
    from conditional import K,Q,loghi,display,up,sq
    a=F(len(values),1000)
    low=F(4,1000)*(F(55,10**8)*sum(values)+F('.028357322')*len(values))
    low+=F(36,10)*(a+F(2,5)*F(loghi(3*a.denominator,3*a.denominator-5*a.numerator),Q))
    n,m=210000,40000
    G=[0]*(4*m+1)
    mid=0
    for j in range(3*m,4*m):
        v=loghi(j+1-2*m,m)
        G[j+1]=G[j]+up(v,j-m)
        delta=up(v*m,j*(j-m))
        w1=min(F(2*(j+1)-3*m,10*(j+1)-5*m),F(3*m,5*(j+m)))-a
        w2=max(F(0),F(4*m,7*(j+m))-F(69,500))
        w=w1+w2
        assert w1>=0
        mid+=up(delta*w.numerator,w.denominator)
    central=long=0
    for i in range(n*a.numerator//a.denominator,182*n//1000):
        t=i+1
        if t*500<=69*n:
            ci=F(5*(n-t),3*n-5*t)
            if t*15<=2*n:
                idx=max(3*m,up((3*n-5*t)*m,2*n-10*t))
            else:
                idx=up((9*n-15*t)*m,4*n-15*t)
        else:
            ci=sq.g.c_inv(t,n)
            idx=3*m
        assert idx<=4*m
        r=2*ci*(1+F(G[idx],Q))/K-1
        R=up(r.numerator*Q,r.denominator)
        assert 0<R<Q//4
        central+=Q+sq.rho_int(i,n,R)
        if 25*i<3*n:
            long+=loghi(20*(n-2*i),17*n-15*i)
        if 1000*t in (120*n,138*n,163*n,169*n,182*n):
            # all of mid must have been used by x=1/7, do not print partial.
            if 7*t<n:continue
            terms=[low,F(4*central,n*Q)*K,F(16*mid,Q),F(8*long,n*Q)*K]
            print('end, marked, central, middle, long, sum',F(t,n),*[display(y) for y in terms+[sum(terms)]])

def sample():
    # Wide finite p range: check only the identity and shape, not asymptotics.
    from math import isqrt,log
    X=1<<18
    f=list(range(2*X+4))
    for i in range(2,isqrt(len(f)-1)+1):
        if f[i]==i:
            for k in range(i*i,len(f),i):f[k]=min(i,f[k])
    def labels(m):
        out=[]
        while m>1:out.append(f[m]);m//=out[-1]
        return out
    def Fm(m,q):
        ds=[(1,1)]
        for p in set(q):ds+=[(b*p,-s) for b,s in ds]
        return sum(s*max(0,1-2*log(d)/log(m))**2 for d,s in ds)
    for h in (-2,2):
        num=omitted=raw=joint=lower=0
        for p in (5,7,11,13,17,19,23,29,31,37,41,43):
            for m in range(X//p+1,2*X//p+1):
                if f[p*m+h]!=p*m+h:continue
                b=labels(m);num+=1
                val=Fm(m,b)
                if b[0]<=p:
                    omitted+=1
                    if val>1e-12:raw+=1
                    continue
                if val< -1e-12:lower+=1
                if len(b)>2 or len(set(b))<len(b):continue
                joint+=1; x=log(p)/log(p*m)
                tariff=1 if len(b)==1 else 2*log(b[0])/log(m)
                assert Fm(p*m,[p]+b)<=4*x*(1-x)*tariff+1e-12
                assert tariff<=.55*max(val,0)+max(tariff-.55*val,0)+1e-12
        print('actual finite',h,num,omitted,raw,joint,lower)

def main():
    import sys
    sample()
    for mo in ['M','I','II']:
        v=costs(mo)
        if '--rows' in sys.argv: print(mo,v)
        print(mo,len(v),min(v),max(v))
        finish(mo,v)
if __name__=='__main__':main()

