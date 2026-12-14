"""LD65. Directed rational upper prices and integer support checks. Standard library."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from functools import lru_cache
from reclaim52 import floor_rough, lg, K, GRID, DEN, down, up
assert sha256(Path(__file__).with_name('reclaim52.py').read_bytes()).hexdigest().startswith('0375b378')
assert GRID==10000 and K==F(324331,100000)
D=10**25
V, W = 2500, 2689
def curve():
    w={}; paid=0
    for i in range(3050,1999,-1):
        v=floor_rough(i)
        if v>paid:
            w[i]=F(v-paid,DEN)
            paid=v
    assert (len(w),min(w),max(w))==(992,2057,3048)
    lo=hi=0; dl=du=D; low=[]; high=[]
    for i in range(4800):
        if i in w:
            dl-=up(2*w[i]*hi/K)
            du-=down(2*w[i]*lo/K)
        assert 4*D//5<dl<=du<=D
        low.append(dl); high.append(du)
        lo+=dl//GRID; hi+=up(F(du,GRID))
    assert F(D,lo)<5
    # Linearly interpolated lower knots; at the last knot do not include endpoint 1.
    alpha=F(1)-F(1,10**10)
    h=[alpha*t/hi for t in low]
    y=[F(0)]
    for a in h: y.append(y[-1]+a/GRID)
    assert y[-1]<1 and y[2057]>F(4,10)
    return h,y
def lg3():
    return lg(F(2))+lg(F(3,2))
def show(x):
    d=down(10**14*x)
    return d,d+1
def prices(h,y):
    u=F('0.56021')
    assert y[V]>u
    q=16*lg(F(4,3))-4+lg3()
    old=F('5.3721869580514487')
    base=u*u*(K*q-4)
    print('Directed 1e14 brackets: Q^2 cap integral, u^2, saving and price:',*[show(x) for x in (q,u*u,base,old-base)])
    imp=sum(t*t for t in h[:V])/GRID
    j=y[V]**2*lg3()
    for i in range(V):
        a=h[i]; b=y[i]-a*i/GRID
        assert b>=0
        if b:
            j+=b*b*lg(F(i+1,i))
        j+=(a+b)**2*lg(F(GRID-i,GRID-i-1))-a*a/GRID
    assert j>=u*u*q
    gains=F(0)
    for i in range(V+1,W+1):
        arg=F(GRID-i,i)
        assert 2<arg<=3
        z=lg(F(2))+lg(arg/2)-1
        assert z>0
        gains+=(y[i]**2-y[i-1]**2)*z
    add=K*gains
    gain=K*j-imp+add
    print('Y[2500], Y[2689], Y[2689]^2:',*[show(x) for x in (y[V],y[W],y[W]**2)])
    print('I H, J H (lower), low saving (lower), extension (lower):',*[show(x) for x in (imp,j,K*j-imp,add)])
    print('Net gain (lower), M+(1+alpha)B upper, difference to sufficient gate:',*[show(x) for x in (gain,old-gain,old-gain-F('2.17586184757'))])
    assert gain>base
def integers(y):
    # Dyad X=2^16; index i=floor(10000 log_X d) exactly, not a numerical logarithm.
    X=65536; lpf=[0]*(2*X+3)
    for p in range(2,len(lpf)):
        if lpf[p]==0:
            for d in range(p,len(lpf),p): lpf[d]=p
    def factors(n):
        t=[]
        while n>1:
            p=lpf[n]; n//=p; t.append(p)
        return t
    @lru_cache(None)
    def idx(d):
        return (d**625).bit_length()-1 if d<X else GRID
    @lru_cache(None)
    def f(d):
        return 1-y[idx(d)] if d<=256 and idx(d)<4800 else F(0)
    @lru_cache(None)
    def short(d):
        return y[V]-y[min(idx(d),V)]
    def pairs(t):
        a=[(1,1)]
        for p in sorted(set(t)): a += [(d*p,-e) for d,e in a]
        return a
    @lru_cache(None)
    def R(d):
        return sum(e*f(z) for z,e in pairs(factors(d)))
    for h in (-2,2):
        obs=[0]*7
        for n in range(X+1,2*X+1):
            if lpf[n+h]!=n+h: continue
            t=factors(n); j=len(t); E=int(j%2==0)
            prime=j==1; sem=j==2 and t[0]!=t[1]
            x=idx(t[-1]); J=int(x>2060)
            A=R(n)**2
            B=sum(e*short(z) for z,e in pairs(t))**2
            C=y[min(W,max(V,x))]**2-y[V]**2
            F0=E*A-sem*(B+C)
            assert F0>=0
            assert (-1)**j*A+prime*(1+y[W]**2)<=F0+B+(y[W]**2-y[V]**2)*J
            obs[0]+=1;obs[1]+=prime;obs[2]+=sem;obs[3]+=sem and x>V
            if j==len(set(t)) and t[-1]>3:
                # Genuine support test with Y=3,D=300; includes m=1.
                rhs=0
                for q,mu in pairs(t):
                    Cq=mu*(sum(R(d)**2 for d,_ in pairs(factors(q)))-2)
                    if q>300 and lpf[q]==q:
                        assert Cq==0
                    else:
                        rhs+=Cq
                        if q==n:
                            obs[4]+=1;obs[5]+=Cq!=0
                assert rhs==(-1)**j*A
                obs[6]+=1
        print('finite row/h',h,obs)
if __name__=='__main__':
    h,y=curve()
    prices(h,y)
    integers(y)
