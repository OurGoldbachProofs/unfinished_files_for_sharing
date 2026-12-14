"""R96 LD37. Upper bound for the k=7 positive part; Python 3.10+, .NET x64."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
from struct import pack,unpack
import tempfile,os,subprocess,sys
assert __debug__
HERE=Path(__file__).resolve().parent
from fractions import Fraction as F
from math import comb, factorial as fac
from functools import lru_cache
def rh(n,h,x):
    return sum((-1)**i*comb(n,i)*F((x-i)**(n-1),fac(n-1)) for i in range(min(h,n)+1))
def poly_j(n,h,inv=0):
    r=[0]*n
    for i in range(min(h,n)+1):
        for j in range(n):
            r[j]+=(-1)**i*comb(n,i)*F((h-i+inv)**(n-1-j)*((-1)**(j*inv)),fac(j)*fac(n-1-j))
    return r
@lru_cache(None)
def mom(d,s,m,c,lower=0):
    total=0
    for h in range(max(0,d+s-7,lower),min(s,d)):
        a=poly_j(s,h)
        b=poly_j(7-s,d-h-1,1)
        total+=sum(u*v*comb(m,r)*(h-c)**(m-r)/(i+j+r+1)
                   for i,u in enumerate(a) for j,v in enumerate(b) for r in range(m+1))
    return total/rh(7,d,d)
def cell(d):
    u=F(d,7)
    out=[rh(7,d,d),mom(d,1,2,u)]
    for s in range(1,4):
        assert mom(d,s,0,0)==1 and mom(d,s,1,0)==s*u
        out.append(mom(d,s,4,s*u))
    for s,b in [(2,1),(3,1),(3,2)]:out.append(mom(d,s,2,b,b))
    return out

def up(x):
    assert 0<x<15
    return F(isqrt((x*10**48)//1)+1,10**24)
def binary(q):
    x=float(q)
    assert abs(F(x)-q)*2**52<=abs(q)
    return str(unpack('=q',pack('=d',x))[0])
def rows():
    for d in range(1,7):
        g,v,a,b,c,m1,m2,m3=cell(d)
        assert F(1,100)<v<F(1,10)
        assert g*720==[1,57,302,302,57,1][d-1]
        assert all(0<=w<=4 for w in (m1,m2,m3))
        data=[g,v,42*up(a-v*v),2*up(b-F(25,9)*v*v),2*up(c-4*v*v),m1,m2,m3,2*up(b),2*up(c)]
        assert max(data)<5
        yield ' '.join(map(binary,data))
def replay(grids):
    assert sha256((HERE/'Slice37.cs').read_bytes()).hexdigest().startswith('d27476bd')
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Slice37.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/platform:x64','/out:'+str(exe),str(HERE/'Slice37.cs')])
        inp=('\n'.join(rows())+'\n').encode('ascii')
        for m,j in grids:
            assert m%2==0 and 150<=m<=300 and 2<=j<=6
            for row in subprocess.check_output([str(exe),str(m),str(j)],input=inp).splitlines():
                yield tuple(map(int,row.split()))
from ast import literal_eval
GRIDS=[(220,4),(300,3),(210,3),(260,4),(240,3),(270,3)]
expected=[tuple(map(int,z.split())) for z in """220 6 60394465 9986795351581738
220 5 72993721 11967358199667943
220 4 87393632 14264956609875621
300 6 482994065 13228823499147098
300 5 550528298 14999371040388313
300 4 624505555 16971345558973890
300 3 705177840 19191679570331981
210 6 43859705 9479446016432852
210 5 53604393 11480277410984292
210 4 64832678 13819317464232434
210 3 77648664 16578689362358208
260 6 187011856 11770667757752132
260 5 218340156 13651375497798341
260 4 253257452 15781482804792922
240 6 109178667 10924867533920075
240 5 129470302 12858140117416356
240 4 152343585 15071596770922611
240 3 177943689 17631519296829145
270 6 240562178 12162490293711594
270 5 278962952 14015918131337242
270 4 321553428 16105235745439497
270 3 368527947 18485575736279572""".splitlines()]
sur={40:(61981787542,53393372463,34383883315),
     45:(46013768934,38924551637,23493684178),
     50:(34553971768,28712135599,16233993307),
     55:(26185527843,21393860735,11358981181),
     60:(19990426961,16089642587,8064568490),
     65:(15365685883,12213108691,5826144142),
     70:(11891547180,9360910697,4295037177),
     75:(9267634076,7251683529,3240494128),
     80:(7277828552,5683571927,2508175387),
     90:(4608276361,3629866170,1627445908),
     100:(3040092009,2455444512,1163649734)}
assert sha256((HERE/'curve36.py').read_bytes()).hexdigest().startswith('7ea8029d')
import curve36 as c
from curve36 import tr,cp
R,L=tr.R,tr.L
def mix(H,j,l,V,poly):
    assert l==1 or l<=6 and poly
    total=0
    for m in range(2*j,V):
        a,b=H[j][m],H[l][2*V-1-m][:R+1]
        assert 2*V-1-m>=28+2*l
        if poly:  # times (V-m-z)^2
            v=V-m
            a=[(a[i] if i<=L else 0)*v*v-2*v*(a[i-1] if 1<=i<=L+1 else 0)+(a[i-2] if i>=2 else 0) for i in range(L+3)]
        total+=sum(x*sum(y*z for y,z in zip(tr.T[i],b)) for i,x in enumerate(a))
    return F(total,2*tr.D*tr.Q**2*(V*V if poly else 1))

def signed(H,k,V):
    a=F(H[k][2*V][0],tr.Q)
    for j in range(1,k):
        a+=(-1)**j*mix(H,j,k-j,V,True)
    return V*a

def tail11(vs):
    # LD33 for 13..21; LD34 for 11. Extend the last half-cell expansion to m >= 40.
    h=tr.hs(7,F(0))
    s={v:1-F(4,v)-signed(h,3,v)-signed(h,5,v)-signed(h,7,v)+F(1,10**6) for v in vs}
    assert F(10**12,14*15**36)<F(1,10**29)
    assert F(400,fac(20))+F(128,40*fac(19))<F(1,10**14)
    t0=c.tail23()
    t={v:t0 for v in vs}
    for k in range(13,22,2):
        h=tr.hs(k,F(4,k))
        r0,s0=tr.en.bound(k)
        g=tr.invgamma(k)
        for v in vs:
            vmin=F(h[k][2*v][0],tr.Q)-mix(h,k-1,1,v,False)
            mass=6*fac(k)*g*(vmin+F(1,10**9))/v**3
            t[v]+=s0*tr.en.sqrt_up(min(mass/r0,1))
    k=11
    cp.end2=cp.tail(cp.R,40)
    t0,b,e,f=map(F,('1.78','4.5','.621','.071'))
    h1,h0,atom=cp.solve(k,t0)
    C=cp.spectral(k,t0,b,e,f)
    B=cp.B; q=cp.Q; R0=tr.invgamma(k)
    for v in vs:
        p0=p1=0
        for m in range(2*k-2,v):
            h,r,i,d=h0[m];u,w,z,_=atom[2*v-1-m]
            assert 2*v-1-m>=40
            T=cp.pair(h,u);p0+=T
            p1+=T+cp.pair(d,u)+2*(cp.pair(r,w)+cp.pair(i,z))
        def nn(j,P):
            return 6*fac(k)*R0/v**3*(F(h1[2*v][j][0],q)-F(P,2*q*q*B)+F(1,10**9))
        t[v]+=tr.en.sqrt_up((nn(0,p0)+b*nn(3,p1)/(k*k))*C)
    return s,t

def t9(run):
    def file(name,pin):
        raw=(HERE/name).read_bytes()
        assert sha256(raw).hexdigest().startswith(pin)
        return list(map(literal_eval,raw.decode().splitlines()))
    old=file('curve36-boxes.txt','f9b01996979f')
    small=file('cube37-nine.txt','eac5cee24a')
    if run:
        for (v,new),oldrow in zip(c.boxes(9,F(2,3),134,[40,45],True),small,strict=True):
            assert new==oldrow,v
    vs=[40,45]+c.V1+c.V2+[75]
    aa=small+old[8:]+file('cube35-k9.txt','eb70820af903')
    return {v:c.certify(9,F(2,3),192 if v==75 else 134 if v<=70 else 157,v,b)
            for v,b in zip(vs,aa,strict=True)}
def table():
    assert len(list(rows()))==6
    verify='--replay' in sys.argv
    for m,j in GRIDS:
        if verify or '--m='+str(m) in sys.argv:
            assert list(replay([(m,j)]))==[r for r in expected if r[0]==m]
            print('M scratch replay:',m,flush=True)
    vs=sorted(sur)
    p={}
    for m,j,count,price in expected:
        if m%j==0 and m//j in vs:
            p[m//j]=min(p.get(m//j,1),F(price,10**18))
    assert sorted(p)==vs
    a=t9(verify or '--nine' in sys.argv)
    i,t=tail11(vs)
    print('V,P7+,T9,T11+,I9+,high (up x10^12); R96d: h=-2 B+R for M/I/II, gap II (down x10^9)')
    caps={40:37626628102,45:42363020398,50:46558293085,55:50655114057,60:53763676251,65:57011784339,70:60290647976,75:62237739836,80:65032318373,90:69049988182,100:72514905086}
    for v in vs:
        high=F('3.24331')*(p[v]+(a[v]+i[v]+t[v])/2)
        assert c.up(high)==caps[v]
        best=[4-F(8,v)-F(e,10**12)-high-F('1.298723762588') for e in sur[v]]
        ref=F('2.5420601')-(4+8*tr.co.loglo(2-F(4,v)))/v
        print(v,*map(c.up,[p[v],a[v],t[v],i[v],high]),*[int(x*10**9//1) for x in best+[best[2]-ref]])
if __name__=='__main__':
    table()
