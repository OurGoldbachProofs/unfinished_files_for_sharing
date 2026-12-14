"""R96 LD35. Product cubature for the truncated square, Python >=3.10 / C# x64."""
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

N,G,D,L=192,32,20,120
C=10**110
R=F(32,25)
assert F(R+1/R-2,4)*38 < F(3,5)
def ceil(p,q):
    return -(-p//q)
def rules():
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
    z=[[0]*(L+1)]*(72*G+1);r=z
    for j in range(1,k+1):
        y=[]; e=[]
        for m in range(72*G+1):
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
                assert t[i]>10**25*f[i], (k,j,m,i,t[i],f[i])
                yield binary(t[i],C)
        z,r=y,e
def cube(k,b):
    assert sha256((HERE/'Cube35.cs').read_bytes()).hexdigest().startswith('b9a0877b')
    with tempfile.TemporaryDirectory() as tmp:
        source=Path(tmp)/'p.txt';exe=Path(tmp)/'Cube35.exe'
        with source.open('w',encoding='ascii') as out:
            for value in (k,N,D,G): print(value,file=out)
            for p,q in rules():print(binary(p,q),file=out)
            for value in table(k,b):print(value,file=out)
        print('input',k,sha256(source.read_bytes()).hexdigest()[:16],flush=True)
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/platform:x64','/out:'+str(exe),str(HERE/'Cube35.cs')])
        out=subprocess.check_output([str(exe),str(source)])
    return [list(map(int,row.split())) for row in out.decode().splitlines()]
def volume(k,b):
    # h_j(v) for exponent +b rather than -b.
    J=174;B=10**68
    tail=ceil(B*10**12,2**J)
    u,v=b.numerator,b.denominator
    z=[[0]*(J+1)]*151;r=z
    for j in range(1,k+1):
        y=[None]*(2*j);e=[None]*(2*j)
        for m in range(2*j,151):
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
    for m in range(2*k-2,75):
        a=body[m];x=atom[149-m][:l+1]
        value+=sum(q*sum(s*v for s,v in zip(x,ns)) for q,ns in zip(a,nr))
    return F(z[150][0],B)-F(value,2*den*B*B)+F(1,10**9)
def certify(k,b,pin):
    main=full=0
    shape=[]
    for p in range(k):
      for q in range(k-p):
        for r in range(min(q+1,k-p-q)):
            s=k-p-q-r
            for j in range(3):
                if (j<2 and s<=p) or (j==1 and q==0) or (j==2 and p==0):continue
                shape.append((p,q,r,s,j))
    path=HERE/f'cube35-k{k}.txt'
    assert sha256(path.read_bytes()).hexdigest().startswith(pin)
    base=literal_eval(path.read_text())
    assert len(shape)==len(base)
    rows=[(*s,y) for s,y in zip(shape,base)]
    if '--replay' in sys.argv:
        rows=cube(k,b)
        assert shape==[tuple(row[:-1]) for row in rows]
        assert [row[-1] for row in rows]==base
    for row in rows: assert 0<=row[-1]<10**18
    for p,q,r,s,j,y in rows:
        y*=(2 if q>r else 1)
        main+=(-1)**(q+r)*y
        full+=y
    amax=F(7)**4*F(76)**(k-1)*F(40)**4
    err=12*amax*(R**(1-2*N)/(R-1)+F(N,10**60))
    # a 1e-14 absolute guard per rounded bin, additional row multiplicity 2.
    err*=2*len(rows)
    assert err<F(1,10**10),err
    assert full<10**20
    tot=F(main+4*len(rows),10**14)+F(full+1,10**25)+err
    print('box totals',k,len(rows),main,full,float(tot),float(err))
    V=75
    P=volume(k,b)
    new=4*tr.en.sqrt_up(P*tot)/V
    print('new',float(P),float(new),flush=True)
    return new
def old(k,params):
    t,b,e,f=map(F,params)
    p,z=cp.priced(k,75,cp.solve(k,t))
    qcost=cp.spectral(k,t,b,e,f)
    til=cp.ph.sqrt_up((p+b*z)*qcost)
    h=tr.hs(k,F(4,k));r0,s0=tr.en.bound(k)
    h0=F(h[k][150][0],tr.Q)-tr.mix(h,k-1,1,75,False)
    raw=6*fac(k)*tr.invgamma(k)*(h0+F(1,10**9))/75**3
    return min(til,s0*tr.en.sqrt_up(min(raw/r0,1)))
def report():
    t=F('.036489929')
    for k,b,pin,par in [(7,F(15,16),'9ec5c553f093',('1.68','4.5','.824','.131')),
                         (9,F(2,3),'eb70820af903',('1.78','4.9','.709','.093'))]:
        new=certify(k,b,pin)
        prev=old(k,par)
        print('previous',k,float(prev))
        t+=new-prev
    h=F('3.24331')*(t+F('.01075872'))/2
    print('ordinary abs, true upper',float(t),float(h))
    for s,err in [('LD33','.01280010'),('M','.010573261'),('I','.008147087'),('II','.003277004')]:
        y=4-F(8,75)-F(err)-h
        base=y-F('1.303399003')
        minus=base+F('.0007173255')
        print(s,*[x*10**9//1 for x in [y,base,minus,y-F('.56709459')-F('.669130224'),y-F('.56709459')-F('.668858424')]])
if __name__=='__main__':report()
