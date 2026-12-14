"""R95 LD33. Directed Taylor and beta-convolution certificate; Python >=3.10."""
from fractions import Fraction as F
from math import factorial as fac
import contextlib,io,sys
from pathlib import Path
from hashlib import sha256
assert __debug__
here=Path(__file__).resolve().parent
src=here.parents[1]/'round90/long-divisors'
sys.path.append(str(src))
assert sha256((src/'energy_check.py').read_bytes()).hexdigest().startswith('222d012f')
assert sha256((here/'coarse_check.py').read_bytes()).hexdigest().startswith('8ab3836a')
import energy_check as en
with contextlib.redirect_stdout(io.StringIO()):
    import coarse_check as co

# Schauder/Taylor receipts. V=1/a, 60<=V<=150.
VLS=[75,80,100]
L,R=140,36
C=10**12
Q=10**60
def ceil(x,y):return -(-x//y)
tail=ceil(C*Q,2**L)
tail2=ceil(C*Q,19*20**R)
assert 3**25 < C and max(VLS)<=150 and min(VLS)>=60
assert 3*150**2*8<10**6

def hs(k,b):
    # h_j(m/2+z/2), with 0<=z<=1; radii count Q^{-1} units.
    U=2*max(VLS)
    rows=[[None]*(U+1) for j in range(k+1)]
    ZERO=(L+1)*[0]
    oldr=[[0]*(L+1) for m in range(U+1)]
    for j in range(1,k+1):
        c=(b*j-1).numerator
        d=(b*j-1).denominator
        er=[[0]*(L+1) for m in range(U+1)]
        for m in range(2*j,U+1):
            if m==2*j:
                z=[int(j==1)*Q]
                E=er[m]
            else:
                z=[sum(rows[j][m-1])]
                E=er[m]; E[0]=sum(er[m-1])+tail
            a=rows[j-1][m-2] if j>1 else ZERO
            r=oldr[m-2]
            for n in range(L):
                f=c-n*d
                den=m*(n+1)*d
                z.append((f*z[-1]+d*a[n])//den)
                E[n+1]=(abs(f)*E[n]+d*r[n])//den+2
            assert sum(E)+tail+tail2<10**36
            rows[j][m]=z
        oldr=er
    return rows

D=fac(L+R+3)
T=[[fac(i)*fac(j)*(D//fac(i+j+1)) for j in range(R+1)] for i in range(L+3)]
# Directed per-half-cell product integration; denominator 2D Q^2.
def mix(H,j,l,V,poly):
    assert l==1 or l<=4 and poly
    total=0
    for m in range(2*j,V):
        a,b=H[j][m],H[l][2*V-1-m][:R+1]
        assert 2*V-1-m>=40+2*l
        if poly:  # times (V-m-z)^2
            v=V-m
            a=[(a[i] if i<=L else 0)*v*v-2*v*(a[i-1] if 1<=i<=L+1 else 0)+(a[i-2] if i>=2 else 0) for i in range(L+3)]
        total+=sum(x*sum(y*z for y,z in zip(T[i],b)) for i,x in enumerate(a))
    return F(total,2*D*Q**2*(V*V if poly else 1))

def signed(H,k,V):
    a=F(H[k][2*V][0],Q)
    for j in range(1,k):
        a+=(-1)**j*mix(H,j,k-j,V,True)
    return V*a

def invgamma(k,n=100000):
    # gamma(n+beta)/gamma(n)>= (n-1)^beta
    y=Q
    for j in range(1,n):
        y+=ceil(4*y,j*k)
    return F(4*y,k*Q)**k/(n-1)**4

def higher(Vs):
    h=hs(5,F(0))
    I={}
    for v in Vs:
        m3=signed(h,3,v);m5=signed(h,5,v)
        I[v]=1-F(4,v)-m3-m5+F(1,10**6)
        print('signed',v,*[round(float(q),10) for q in (m3,m5,I[v])],flush=True)
    t={v:F(204,10**6) for v in Vs}
    for k in range(7,22,2):
        h=hs(k,F(4,k))
        r0,s0=en.bound(k)
        g=invgamma(k)
        for v in Vs:
            vmin=F(h[k][2*v][0],Q)-mix(h,k-1,1,v,False)
            mass=6*fac(k)*g*(vmin+F(1,10**9))/v**3
            assert mass>0
            t[v]+=s0*en.sqrt_up(min(mass/r0,1))
            print('bound',k,v,*[round(float(q),10) for q in (mass,t[v])],flush=True)
    return t,I

A=8*F('.286')/F('.068')*((F('.5')+2*F('1.8'))/8+F('2.7')/24)
assert A<F('21.1')
D0=F('.0227')
assert 7*(F('.5')+D0)+5*F('.068')<4
assert 19*(F('.5')+D0)+F('.068')<10 and 2*D0+F('.018')<F('.068')
def report(Vs):
    t,I=higher(Vs)
    for v in Vs:
        delta=v*D0
        assert delta*co.N==int(delta*co.N)
        J=co.J(delta)
        cost=F('21.1')/v**2+F('2.288')*J/v+F(28,fac(int(F(v,2)+delta-7)))
        high=F('3.24331')*(t[v]+I[v])/2
        floor=4-F(8,v)-cost-high
        anysign=floor-F('1.303399003')
        minus=anysign+F('.0007173255')
        removed=(4+8*co.loglo(2-F(4,v)))/v
        ordinary=F('2.5420601')-removed
        if v==75:
            assert I[v]<F('.01075872') and t[v]<F('.03976866')
            assert cost<F('.01280010') and high<F('.08193798')
            assert floor>F('3.79859526')
            assert anysign>F('2.49519626') and minus>F('2.49591358')
            assert minus-ordinary>F('.07823946')
        if v==80: assert high<F('.08465308') and floor>F('3.80523312')
        if v==100: assert high<F('.09367973') and floor>F('3.82205260')
        print('receipt',v,*[round(float(q),12) for q in (J,cost,high,floor,anysign,minus,ordinary,minus-ordinary)],flush=True)
if __name__=='__main__':
    report(VLS)