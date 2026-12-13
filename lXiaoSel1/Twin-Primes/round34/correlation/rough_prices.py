"""R34. Directed standard-library certificates. F = Fraction, N is the renewal mesh."""
from fractions import Fraction as F
from functools import lru_cache
assert __debug__
N=126000
Q=10**14
D=F('.6')
sixth=F(1,6)
seventh=F(1,7)
alpha=F('.18')
gain_u = {seventh:F('.010287323139883'),sixth:F('.030438709633953'),alpha:F('.046163463704636')}
gain_l = {sixth:F('.08871853282407'),alpha:F('.10847357958622')}
def loglo(x):
    z=(x-1)/(x+1)
    assert 0<=z<=F('.5')
    return 2*sum(z**j/j for j in range(1,66,2))
def logup(x):
    z=(x-1)/(x+1)
    return loglo(x)+2*z**67/(67*(1-z*z))
def arc(z,c=F(1),upper=False):
    # integral_0^z log((1+v)/(1-v))/(c-v) dv. positive power-series coefficients
    assert 0<=z<c<=1
    d=s=F(0)
    for n in range(1,101):
        d=(d+F(2*(n%2),n))/c
        s+=d*z**(n+1)/(n+1)
    # d_n <= 2n*c^(-n)
    if upper:s+=2*z*(z/c)**101/(1-z/c)
    return s
def U(b):
    x=D/b-2
    assert 1<=x<=3
    gain=gain_u[max(u for u in gain_u if u<=b)]
    return 2/D*(1+arc((x-1)/(x+1),upper=True))-gain
def L(a):
    assert sixth<=a<=F('.25')
    gain=gain_l[max(u for u in gain_l if u<=a)]
    return F(7,2)*loglo(F(3))-4*logup(6*a/(1-a))+gain
@lru_cache(None)
def mass(a):
    # T_j(s)=s f_j(s), monotonically increasing for s>=a. Evaluate T_j(1).
    h=N*a
    assert h.denominator==1
    h=int(h)
    lo=[Q]*(N+1);hi=[Q]*(N+1)
    c1=c2=0
    bylength={}
    for k in range(2,N//h+1):
        newlo=[0]*(N+1);newhi=[0]*(N+1)
        for i in range(k*h,N):
            newlo[i+1]=newlo[i]+lo[i-h]//(i+1-h)
            newhi[i+1]=newhi[i]+(hi[i+1-h]+i-h-1)//(i-h)
        lo=newlo;hi=newhi
        c1+=lo[N];c2+=hi[N]
        bylength[k]=(F(lo[N],Q),F(hi[N],Q))
    assert c1<=c2
    return F(c1,Q),F(c2,Q),bylength
def calc(a,b):
    cl,cu,mt=mass(a)
    bl,bu,_=mass(b)
    ell=L(a); top=U(b)
    assert cl>0 and top>=bu
    # Exact and three companion minorants.
    base=ell-cu*(top-bl)
    old=base-6*mt.get(5,(0,0))[1]*bu
    cap23=old-6*mt.get(4,(0,0))[1]*bu
    m3=mt[3][1]
    giantmin=arc(1-4*a,1-2*a)
    m0=m3-giantmin
    assert 0<m0<=m3
    short=old-2*m0*(top-bl)
    fmt=[cl,cu,mt.get(5,(0,0))[1],top,ell,base,old,cap23,short,m0]
    print(float(a),float(b),*[f'{float(t):.10f}' for t in fmt])
    return base,old,cap23,short
print('a b cl cu m5 U L exact w0 2/3 half G0')
for a,v,w in [(sixth,'.48801','.47558'),(alpha,'.21656','.21515'),
              (F('.185'),'.08333','.08290'),(F('.188'),'.00110','.00093')]:
    x=calc(a,a)
    assert x[0]>F(v) and x[1]>F(w)
for a,v,w in [('.20','.44662','.18485'),('.21','.34055','.20869'),('.22','.23017','.17524'),
              ('.225','.17365','.14202'),('.23','.11637','.10024'),('.235','.05843','.05165')]:
    x=calc(F(a),seventh)
    assert x[0]>F(v) and x[2]>F(w)
x=calc(F('.25'),seventh)
assert L(F('.2'))>F('2.33175') and U(seventh)<F('3.973202')
