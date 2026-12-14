"""R111. Independent directed bounds for z.7. Standard library only.
No imports of earlier scripts or intermediate arrays. Run with Python 3.
"""
from math import factorial, prod
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr, combinations
from hashlib import sha256
from time import perf_counter

K=F(324331,100000)
Z=10**14                     # G endpoints
PAD=400                       # 4e-12 smooth perturbation
S=10**24                      # integral units
W=10**11                      # LD52 masses
Y=10**37                      # directed linear recurrence
PREC=10**39                  # reconstruct mass floors
def ceil(n,d):
    return -(-n//d)

def printq(x,low=True,digits=18):
    u=x*10**digits
    a=u.numerator//u.denominator if low else ceil(u.numerator,u.denominator)
    return ('-' if a<0 else '')+str(abs(a)//10**digits)+'.'+str(abs(a)%10**digits).zfill(digits)

def lnlow(a,b):
    """Absolute error below 101/PREC. Atanh series, termwise floors."""
    x,h=a-b,a+b
    assert 3*abs(x)<=h
    # tail <=2*(1/3)^201/(201*(1-1/9))
    u,v=2*PREC*x,h
    total=0
    for i in range(1,200,2):
        total+=u//(i*v)
        u*=x*x
        v*=h*h
    return total

def masses():
    # j3 coefficients of log(1/(1-z))/((1-z)(2-z)) as an exact rational
    b=harm=F(0)
    C=[]
    for j in range(1,201):
        harm+=F(1,j)
        b=(b+harm)/2
        C.append(b/(j+1))
    # j4: coefficients of 24-degree majorant, exactly as defined in LD52
    D=[1]+[0]*24
    for _ in range(4):
        D=[sum(factorial(k)*D[j-k] for k in range(j+1)) for j in range(25)]
    E=[F(v,factorial(j+3)) for j,v in enumerate(D)]
    m={}
    for i in range(2000,3051):
        t=min(i,2790)
        v,u=max(t,2500),min(t,2500)
        r=F(9257198354,10**10)*PREC
        r+=2*lnlow(2650*(20000-5*v),v*(20000-5*2650))
        r+=F(16,5)*lnlow(2*(6250-u),3*u)
        z,h=10000-3*t,10000-2*t
        assert 0<3*z<=2*h
        a,c=z*z*PREC,h*h
        j3=0
        for f in C:
            j3+=(a*f.numerator)//(c*f.denominator)
            a*=z
            c*=h
        # 3*(2/3)^202 < 10^-34 tails, plus <=200/PREC
        g=F(10000-4*t,t)
        j4=0
        if g>0:
            for f in reversed(E):
                j4=f-g*j4
            j4*=g**3*F(10000,24*t)
        x=(r-K*(j3+j4*PREC+lnlow(i*(10000-t),t*(10000-i))))/PREC
        # independent error <1e-30; include LD52's 104-term upper tail
        # K*3*(2/3)^106 < 2.102e-18, plus 27-digit fixed point error.
        lo,hi=[max(0,(x+err)*W)//1 for err in (F(-3,10**18),F(3,10**18))]
        assert lo==hi
        m[i]=lo
    nxt=0
    wt={}
    for i in reversed(m):
        if m[i]>nxt:
            wt[i]=m[i]-nxt
            nxt=m[i]
    print('LD52 positive masses',min(wt),max(wt),len(wt),'sum',sum(wt.values()),
          'hash',sha256(str(sorted(wt.items())).encode()).hexdigest())
    assert (min(wt), max(wt),len(wt))==(2057,3048,992)
    return wt

class Profile:
    def __init__(self,wt):
        self.lo=[0]
        self.hi=[0]
        dl=dh=Y
        for i in range(1,4801):
            self.lo.append(self.lo[-1]+dl//10000)
            self.hi.append(self.hi[-1]+ceil(dh,10000))
            u=2*wt.get(i,0)*K.denominator
            v=W*K.numerator
            dl-=ceil(u*self.hi[-1],v)
            dh-=u*self.lo[-1]//v
        assert 0<dl<=dh<=Y and self.lo[-1]*5>Y
        assert max(b-a for a,b in zip(self.lo,self.hi))<10**7
        print('c0 upper',printq(F(Y,self.lo[-1]),False),'r interval',
              printq(F(self.lo[-1],dh)-F(48,100)),printq(F(self.hi[-1],dl)-F(48,100),False))

    def at(self,D):
        @lru_cache(None)
        def envelope(a):
            assert 0<=a<D
            i,r=divmod(a*10000,D)
            if i>=4800:
                return Z,Z
            lo=(self.lo[i]*(D-r)+self.lo[i+1]*r)*Z//(D*self.hi[-1])
            hi=ceil((self.hi[i]*(D-r)+self.hi[i+1]*r)*Z,D*self.lo[-1])
            return max(0,lo-PAD),min(Z,hi+PAD)
        return envelope

def four(G,N):
    D=12000*N
    g=G.at(D)
    rows=ts=vol=cnt=0
    pref=S*2112**3*D
    den0=24*4*Z**2
    @lru_cache(None)
    def en(m,b,tie):
        a,h=g(m-b)[0],g(m+b)[1]
        if tie:
            return a,h,0
        return (a+g(m+b)[0])//2,g(m)[1],h-a
    pairs=list(combinations(range(4),2))
    radii=(264,440,792,792,528,880,880,880,880,528)
    inds=[]
    for bm in range(1,16,2):
        p=[k for k in range(4) if bm & (1<<k)]
        q=[4+j for j,(r,s) in enumerate(pairs) if r in p and s in p]
        inds.append(((1-len(p)+len(q))*Z,p,q))
    base=2472*N
    for i,j,k in cwr(range(N),3):
        u=2*i+1
        v=2*j+1
        w=2*k+1
        x0=base+264*u
        x1=base-88*u+352*v
        x2=base-88*u-176*v+528*w
        x3=base+2112*N-88*u-176*v-528*w
        assert x0+x1+x2+x3==D
        mlt=6 if i==k else 2 if i==j or j==k else 1
        mid=(x0,x1,x2,x3,x0+x1,x0+x2,x0+x3,x1+x2,x1+x3,x2+x3)
        es=[en(m,b,mlt!=1) for m,b in zip(mid,radii)]
        vv=0
        for baseR,p,q in inds:
            left=right=baseR
            diam=0
            for ix in p:
                a,b,c=es[ix]
                left+=a
                right+=b
                diam+=c
            for ix in q:
                a,b,c=es[ix]
                left-=b
                right-=a
                diam+=c
            assert left<=right
            vv+=4*max(left*left,right*right)+diam*diam
        rows+=1
        ts+=int(mlt>1)
        vol+=6//mlt
        den=den0*mlt*(x0-264)*(x1-440)*(x2-792)*(x3-792)
        cnt+=ceil(pref*vv,den)
    assert vol==N**3
    print('simplex',N,'rows',rows,'tie',ts,'vol index',vol,'units up',cnt,'raw',printq(F(cnt,S),False))
    return K*F(cnt,S)

def three(G,N):
    D=10000*N
    g=G.at(D)
    vol=cnt=rows=0
    pref=S*878**2*D
    for i,j in cwr(range(N),2):
        mlt=1+(i==j)
        xl=2060*N+439*i
        xh=xl+439
        yl=2060*N+878*j-439*(i+1)
        yh=yl+1317
        sl=4120*N+878*j
        sh=sl+878
        a=g(xl)[0]
        b=max(0,a+g(yl)[0]-g(sh)[1])
        cnt+=pref*(a*a+b*b)//(mlt*xh*yh*(D-sl)*Z**2)
        rows+=1
        vol+=2//mlt
    assert vol==N**2
    print('triangle',N,'rows',rows,'tie',N,'vol index',vol,'units down',cnt)
    return F(cnt,S)

def decision(I,B):
    cap=F('.0327315451223668')
    capshort=F('.0327315451')
    gap=F('.00061847149')
    checks=(B<cap,B<capshort,I-B>gap,I>F('.0333500166172245'))
    print('upper',printq(B,False),'lower',printq(I),'gap',printq(I-B),
          'full,short,gap,oldI',checks)
    return checks

if __name__=='__main__':
    start=perf_counter()
    G=Profile(masses())
    for N,M in ((96,1024),(107,769)):
        B=four(G,N)
        I=three(G,M)
        decision(I,B)
        print('elapsed s (display only)',round(perf_counter()-start,3))
