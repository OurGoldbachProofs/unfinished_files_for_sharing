"""R96 LD36. Product cubature for the truncated square, Python >=3.10 / C# x64."""
from fractions import Fraction as F
from math import factorial as fac, comb, cos, pi
from pathlib import Path
from hashlib import sha256
from struct import pack,unpack
from ast import literal_eval
import tempfile,os,subprocess,sys,io,contextlib
assert __debug__
HERE=Path(__file__).resolve().parent
PRIOR=HERE.parents[1]/'round95'/'long-divisors'
sys.path.insert(0,str(PRIOR))
for name,pin in [('truncate_check','63c07366'),('clip_phase_check','2790b5ce')]:
    assert sha256((PRIOR/(name+'.py')).read_bytes()).hexdigest().startswith(pin)
import truncate_check as tr
import clip_phase_check as cp

G,D,L=32,20,120
V1,V2=[50,55,60,65,70],[80,90,100]
C=10**110
def ceil(p,q):
    return -(-p//q)
def rules(N):
    # integer recipes only; test monomials in the Chebyshev basis
    A=10**80
    x=[];w=[]
    for i in range(N):
        a=int(A*cos(pi*(i+.75)/(N+.5)))
        for _ in range(9):
            p=0;q=A
            for k in range(1,N+1):
                p,q=q,((2*k-1)*a*q-A*(k-1)*p)//(A*k)
            h=N*(A*p-a*q)
            a-=((A*A-a*a)*q)//h
        x.append((A+a)//2)
        w.append((A*A-a*a)*A**3//(h*h))
    w[-1]+=A-sum(w)
    assert all(A//1000000<a<A-A//1000000 for a in x+w)
    u=[A]*N;v=[2*a-A for a in x]
    for j in range(2*N):
        z=sum(t*s for t,s in zip(w,u))
        err=F(z,A*A)-(F(0) if j%2 else F(1,1-j*j))
        assert abs(err)+F((2*N)**2,A)<F(1,10**60)
        u,v=v,[2*(2*a-A)*q//A-p for p,q,a in zip(u,v,x)]
    return [(q,A) for a,b in zip(x,w) for q in (a,A-a,b)]
def binary(p,q):
    x=float(F(p,q))
    assert 1e-90<x<1e35
    a,b=x.as_integer_ratio()
    assert abs(a*q-b*p)*2**52<=b*p
    return str(unpack('=q',pack('=d',x))[0])
# h_j(j+(m+z)/G); ordinary Taylor coefficients with radii.
TH=ceil(C*6*(L+2),G**(L+1))
def table(k,b):
    assert 0<b<=1 and 7<=k<=9
    assert sum(F(comb(2*k+i-1,i),G**i) for i in [D+1])*2 < F(1,10**18)
    u=b.numerator;v=b.denominator
    z=[[0]*(L+1)]*(96*G+1);r=z
    for j in range(1,k+1):
        y=[]; e=[]
        for m in range(96*G+1):
            if m:
                a=[sum(y[-1])];c=[sum(e[-1])+TH]
            else:
                a=[C*(j==1)];c=[0]
            for i in range(L):
                B=(i+1)*v+j*u
                H=v*(i+1)*(j*G+m)
                a.append((v*z[m][i]-B*a[i])//H)
                c.append(1+(B*c[i]+v*r[m][i])//H)
            y.append(a);e.append(c)
            if not m:continue
            # convert h_j to H_j at y=m/G, descending normalized coordinate
            t=[(-1)**i*a[i] for i in range(D+1)]
            f=c[:D+1]
            for _ in range(j-1):
                for i in range(D+1):
                    t[i]=(G*t[i]+(t[i-1] if i else 0))//m
                    f[i]=1+(G*f[i]+(f[i-1] if i else 0))//m
            for i in range(D+1):
                assert t[i]>10**22*f[i], (k,j,m,i,t[i],f[i])
                yield binary(t[i],C)
        z,r=y,e
def cube(k,b,N,vv):
    assert sha256((HERE/'Cube36.cs').read_bytes()).hexdigest().startswith('5a370bea')
    with tempfile.TemporaryDirectory() as tmp:
        source=Path(tmp)/'p.txt';exe=Path(tmp)/'Cube36.exe'
        with source.open('w',encoding='ascii') as out:
            for value in (k,N,D,G): print(value,file=out)
            for p,q in rules(N):print(binary(p,q),file=out)
            for value in table(k,b):print(value,file=out)
        print('input',vv,k,sha256(source.read_bytes()).hexdigest()[:16],flush=True)
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/platform:x64','/out:'+str(exe),str(HERE/'Cube36.cs')])
        out=subprocess.check_output([str(exe),str(source),",".join(map(str,vv))])
    return [list(map(int,row.split())) for row in out.decode().splitlines()]
def volume(k,b,V):
    # h_j(v) for exponent +b rather than -b.
    J=174;B=10**68
    tail=ceil(B*10**12,2**J)
    u,v=b.numerator,b.denominator
    z=[[0]*(J+1)]*(2*V+1);r=z
    for j in range(1,k+1):
        y=[None]*(2*j);e=[None]*(2*j)
        for m in range(2*j,2*V+1):
            a=[B*(j==1)] if m==2*j else [sum(y[-1])]
            c=[0] if m==2*j else [sum(e[-1])+tail]
            for i in range(J):
                A=(j*u-v*(i+1))
                H=m*v*(i+1)
                a.append((A*a[i]+v*z[m-2][i])//H)
                c.append(1+(abs(A)*c[i]+v*r[m-2][i])//H)
            y.append(a);e.append(c)
            assert sum(c)+tail <10**43
        if j==1:atom=y
        if j==k-1:body=y
        z,r=y,e
    l=40
    den=fac(J+l+1)
    nr=[[fac(i)*fac(d)*(den//fac(i+d+1)) for d in range(l+1)] for i in range(J+1)]
    value=0
    for m in range(2*k-2,V):
        a=body[m];x=atom[2*V-1-m][:l+1]
        value+=sum(q*sum(s*v for s,v in zip(x,ns)) for q,ns in zip(a,nr))
    return F(z[2*V][0],B)-F(value,2*den*B*B)+F(1,10**9)
def shape_of(k):
    main=full=0
    shape=[]
    for p in range(k):
      for q in range(k-p):
        for r in range(min(q+1,k-p-q)):
            s=k-p-q-r
            for j in range(3):
                if (j<2 and s<=p) or (j==1 and q==0) or (j==2 and p==0):continue
                shape.append((p,q,r,s,j))
    return shape
def boxes(k,b,N,vv,run=False):
    shape=shape_of(k)
    runs=cube(k,b,N,vv) if run else []
    for i,v in enumerate(vv):
        cur=runs[i*len(shape):(i+1)*len(shape)]
        if run:assert [tuple(z[:-1]) for z in cur]==shape
        yield v,[z[-1] for z in cur]
    assert not run or len(runs)==len(vv)*len(shape)
def pairs():
    for k,b in [(7,F(15,16)),(9,F(2,3))]:
        for N,vv in [(134,V1),(157,V2)]:
            yield k,b,N,vv
def certify(k,b,N,v,base):
    shape=shape_of(k)
    assert len(base)==len(shape)
    assert all(type(y) is int and 0<=y<10**18 for y in base)
    main=full=0
    for (_,q,r,_,_),y in zip(shape,base):
        y*=(2 if q>r else 1)
        main+=(-1)**(q+r)*y
        full+=y
    R=F('1.36') if v<=70 else F('1.30')
    assert F(R+1/R-2,4)*F(v,2) < F(9,10)
    amax=F(100)**4*(F(v,2)+1)**7
    err=24*len(base)*amax*(R**(1-2*N)/(R-1)+F(N,10**60))
    assert err<F(3,10**12)
    assert full<10**20
    tot=F(main+4*len(base),10**14)+F(full+1,10**25)+err
    P=volume(k,b,v)
    new=4*tr.en.sqrt_up(P*tot)/v
    print('bin',k,v,main,full,'norm*1e12<',up(new),flush=True)
    return new

def up(x):
    return 1+x*10**12//1
def tail23():
    # G~Gamma(4,1) radial variable; integral above 8 exceeds 1/25.
    assert 25*sum(F(8)**j/fac(j) for j in range(4))>F('7.39')**4
    assert sum(F(2)**j/fac(j) for j in range(18))+2*F(2)**18/fac(18)<F('7.39')
    assert F('.92')**23*F('.08')**4>F('.59')**23
    out=0
    for k in range(23,100,2):
        a=F(4,k);p=25*F('.41')**k
        J=F(64)
        for i in range(1,k-2):J*=i*a/(1+i*a)
        c=tr.en.Q/(4*a*tr.en.sin_lower(a/2))
        out+=tr.en.sqrt_up(F(2**(2*k+2),6*fac(k)**2)*p*J*c**k/tr.en.P**2)
    assert out<F('0.000000044')
    return out
def tail11(vs):
    # LD33 for 13..21; LD34 for 11. Extend the last half-cell expansion to m >= 50.
    h=tr.hs(5,F(0))
    s={v:1-F(4,v)-tr.signed(h,3,v)-tr.signed(h,5,v)+F(1,10**6) for v in vs}
    t0=tail23()
    t={v:t0 for v in vs}
    for k in range(13,22,2):
        h=tr.hs(k,F(4,k))
        r0,s0=tr.en.bound(k)
        g=tr.invgamma(k)
        for v in vs:
            vmin=F(h[k][2*v][0],tr.Q)-tr.mix(h,k-1,1,v,False)
            mass=6*fac(k)*g*(vmin+F(1,10**9))/v**3
            t[v]+=s0*tr.en.sqrt_up(min(mass/r0,1))
    k=11
    cp.end2=cp.tail(cp.R,50)
    t0,b,e,f=map(F,('1.78','4.5','.621','.071'))
    h1,h0,atom=cp.solve(k,t0)
    C=cp.spectral(k,t0,b,e,f)
    B=cp.B; q=cp.Q; R0=tr.invgamma(k)
    for v in vs:
        p0=p1=0
        for m in range(2*k-2,v):
            h,r,i,d=h0[m];u,w,z,_=atom[2*v-1-m]
            assert 2*v-1-m>=50
            T=cp.pair(h,u);p0+=T
            p1+=T+cp.pair(d,u)+2*(cp.pair(r,w)+cp.pair(i,z))
        def nn(j,P):
            return 6*fac(k)*R0/v**3*(F(h1[2*v][j][0],q)-F(P,2*q*q*B)+F(1,10**9))
        t[v]+=tr.en.sqrt_up((nn(0,p0)+b*nn(3,p1)/(k*k))*C)
    return s,t
def receipt():
    path=HERE/'curve36-boxes.txt'
    assert sha256(path.read_bytes()).hexdigest().startswith('f9b01996979f')
    data=list(map(literal_eval,path.read_text().splitlines()))
    assert len(data)==16
    z=0
    vs=sorted(V1+V2+[75]);p={v:F(0) for v in vs}
    for k,b,N,vv in pairs():
        for v,trial in boxes(k,b,N,vv,'--replay' in sys.argv):
            if trial:assert data[z]==trial
            p[v]+=certify(k,b,N,v,data[z])
            z+=1
    for k,b,pin in [(7,F(15,16),'9ec5c553f093'),(9,F(2,3),'eb70820af903')]:
        path=HERE/f'cube35-k{k}.txt'
        assert sha256(path.read_bytes()).hexdigest().startswith(pin)
        p[75]+=certify(k,b,192,75,literal_eval(path.read_text()))
    s,t=tail11(vs)
    out={}
    print('V / T7+9 / T11+ / I7+ / true high positive cap / ordinary reference; rounded up x 1e12')
    for v in vs:
        high=F('3.24331')*(p[v]+s[v]+t[v])/2
        model=F('2.5420601')-(4+8*tr.co.loglo(2-F(4,v)))/v
        print(v,*map(up,[p[v],t[v],s[v],high,model]),flush=True)
        out[v]=high,model
    return out
if __name__=='__main__':
    caps=[51346047,55698642,59631584,63204951,66468947,69465546,72230015,77177612,81503353]
    out=receipt()
    for (v,(h,m)),cap in zip(sorted(out.items()),caps,strict=True):
        assert h*10**9<cap
    for mode,E in [('M',10573261),('I',8147087),('II',3277004)]:
        a=4-F(8,75)-F(E+caps[5],10**9)
        l=a-F('1.299035242081');u=a-F('1.298763057223')
        print('V75:L1',mode,*[x*10**9//1 for x in (a,l,u,u-out[75][1])])
