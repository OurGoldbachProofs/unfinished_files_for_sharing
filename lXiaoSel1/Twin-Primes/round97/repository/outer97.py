"""R97r-H. Outer forced pair, exact rational directed grids; no network."""
from fractions import Fraction as F
from functools import lru_cache
assert __debug__
N,S=4000,10**16
def ceil(a,b):assert b>0;return -(-a//b)
def series(a,b):
    t=F(a-b,a+b);assert 0<=t<1
    y=2*sum(t**j/j for j in range(1,42,2))
    return y,y+2*t**43/(43*(1-t*t))
def up(a,b):
    f=series(a,b)[1]
    return ceil(S*f.numerator,f.denominator)
K=F(324331,100000)
tails={a:K*(F(562,a)-1-series(1000-a,a)[0]) for a in (170,175,180)}
@lru_cache(None)
def options(m):
    assert m<=5000
    if m<4620:return 0,180
    def price(a):
        assert 2*10*a<m<4*10*a
        return max(0,(F(20000,m)*series(m-10*a,10*a)[0]-tails[a])*S//1)
    return max((price(a),a) for a in tails)
def omega():
    n=20000;Q=10**18
    s=n*Q;vals=[0]*n
    for i in range(n,6*n):
        s+=vals[i-n];vals.append(ceil(s,i))
    assert 1000*max(vals[5*n:])<562*Q
def calc():
    omega(); assert N%1000==0
    # beta in (j/N,(j+1)/N], x in (i/(2N),(i+1)/(2N)], x<beta/2
    paid=[0]*4;counts=[0]*4
    base=cap=tv=0
    for j in range(N//4,302*N//1000):
        H=N//2-j-1
        # cost parent and arrows via R97h (10), zeta <= .18*(1-beta).
        A=2*S+16*(up(4,3)-S//4)+up(54*(N-j),100*H-18*(N-j))
        for i in range(j+1):
            den,N2=2*N*N*(1+(i==j)),2*N
            xl,xr=i,i+1;yl,yr=2*j-i-1,2*j+2-i
            assert 0<yl<=yr<N
            L1=4*S*(N2-xr)//yr;U1=ceil(4*S*(N2-xl),yl)
            L2=min(4*S*(N2-yr)//xr,64*S*(N2-yr)*xl//(N-yl)**2)
            U2=min(ceil(4*S*(N2-yl),xl) if xl else 10**6*S,ceil(64*S*(N2-yl)*xr,(N-yr)**2))
            lo=L1+L2-8*S;hi=U1+U2-8*S
            assert 0<lo<=hi
            b=4*(j+1)
            t0=4*N-6*(j+1)
            t1=min(N2+yl,4*N-3*yr)
            t=max(t0,t1)
            m=(t-b)*10000//(4*N-b)
            c,a=options(m)
            if c:
                # tests on every witnessed cell: middle load in slot two,
                # R=T-B with B=beta or y. If split first force x.
                free=t-(b if t==t0 else 2*yr)
                assert 3*free>4*N
                assert t==t0 or 4*xr<free
                assert (t-b)*1000>2*a*(4*N-4*j)
            cost=lo*c*N//(den*S*(N-j))
            old=options((t0-b)*10000//(4*N-b))[0]
            base+=lo*old*N//(den*S*(N-j))
            part=0 if t==t0 else 1 if 1000*j<263*N else 2 if 100*j<30*N else 3
            paid[part]+=cost;counts[part]+=int(c>0)
            cap+=ceil(hi*2*N,den*H)
            tv+=ceil(hi*8*N*A,den*H*S)
    print("mesh, scale, positive cells",N,S,counts)
    print("paid group floors; sum; base; cap; absolute",paid,sum(paid),base,cap,tv)
    print("at t=.462",options(4620))
    assert counts==[44440,10816,35755,145]
    assert paid==[151209372910449,18238101754402,44442217021065,36124804195]
    assert (sum(paid),base,cap,tv)==(213925816490111,162668818941205,25060782837029012,406464908843346852)
    assert sum(paid)+2419228963165*1000>26331547*(S//10**8)
if __name__=="__main__":calc()

