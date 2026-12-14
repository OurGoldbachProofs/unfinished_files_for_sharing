"""LD40. Exact grid and adaptive placement for quotient cells. Python 3.10+."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import factorial as fac
import tempfile,sys,os,subprocess
HERE=Path(__file__).resolve().parent
OLD=HERE.parents[1]/'round96'/'long-divisors'
sys.path.insert(0,str(OLD))
import labels39 as D
from labels39 import ceil,modes
assert __debug__
S=10000
A=10**12
cap=1836*A//1000
def tables():
    # arrays indexed by ratio times S, lo/hi for upper and lower prices
    fl=[0]*(12*S+1);fh=fl[:];ul=fl[:];uh=fl[:]
    x=y=0
    a=b=2*S*A
    for r in range(S,12*S+1):
        if r>2*S:
            x+=ul[r-S]
            y+=uh[r-S-1]
        if r>3*S:
            a+=fl[r-S-1]
            b+=fh[r-S]
        fl[r]=x//r;fh[r]=-(-y//r)
        ul[r]=a//r;uh[r]=-(-b//r)
        assert 0<=fl[r]<=fh[r]<=A and 0<=ul[r]<=uh[r]<=2*A
    return fl,fh,ul,uh
fl,fh,ul,uh=tables()
cl=[cap if i<S else min(cap,v) for i,v in enumerate(ul)]
ch=[cap if i<S else min(cap,v) for i,v in enumerate(uh)]
def neg():
    # Reduce LD38 bound by its ordinary five-term difference
    import conditional38 as ss
    tr=ss.tr
    h=tr.hs(5,F(0))
    L=tr.L
    assert L==140
    M=fac(2*L+3)
    T=[[fac(i)*fac(j)*(M//fac(i+j+1)) for j in range(L+1)] for i in range(L+3)]
    def signed(V):
        total=0
        for j in range(1,5):
            l=5-j
            for m in range(2*j,V):
                if 2*V-m<=2*l:continue
                b=h[l][2*V-1-m];a=h[j][m]
                v=V-m
                a=[(a[i] if i<=L else 0)*v*v-2*v*(a[i-1] if 1<=i<=L+1 else 0)+(a[i-2] if i>=2 else 0) for i in range(L+3)]
                total+=(-1)**j*sum(x*sum(y*z for y,z in zip(T[i],b)) for i,x in enumerate(a))
        return V*F(h[5][2*V][0],tr.Q)+F(total,2*M*tr.Q**2*V)
    J=signed(14)
    out=D.D.negative.copy()
    for v in range(7,14):
        out[v]=out[14]+F('3.24331')*(J-signed(v)+F(2,10**6))
    return out
def level(i,V,mode):
    X=F(i+1,1000)
    if mode=='II' and i<=129:
        delta=F('.0333')
        assert 16*delta+91*max(2*delta,X)<F('12.5') and delta<F(1,30)
    elif i>=99:
        delta=0
    else:
        k=19 if mode=='M' else 17
        delta=min(F(1,2*k+4),(F('.5')-5*X)/7,(F('.5')-X)/k)-F('.00001')
        w=max(X,2*delta)
        assert 7*delta+5*w<F('.5') and k*delta+w<F('.5') and delta>0
    assert i*(V+1)>=1000
    return (delta-X/2)*V/(1-X)
def base(i,V,d,negative):
    y=V*S//2
    assert y<=12*S
    # square-cap
    assert (1000-i)*15<=2*1000*V and ((i+1)*V+1000-i)*15<=4000*V
    s0=V*(600-i-1)*S//(1000-i-1)
    assert 3*S<=s0
    U=V*F(uh[min(12*S,s0)],A)
    T=0; d0=d*S//1
    for z in range(S,y):
        h=y-z
        l=max(0,min(2*h-2,h-1+d0))
        T+=h*h*fh[z+1]*ch[l]-(h-1)**2*ul[z+1]*fl[l]
    return U+negative[V]+F(2*T,V*S**3*A*A)
R=[0,3200,200,36,11,6]
def requests():
    for i in range(52,137):
        v=max(7,ceil(F(1000,i))-1)
        z=[ceil(S*level(i,v,m)) for m in modes]
        for j,r in enumerate(R[1:],1):
            if 2*j>=v:continue
            yield ' '.join(map(str,[i,v,j,r,*z]))
def replay():
    assert sha256((HERE/'Adaptive40.cs').read_bytes()).hexdigest().startswith('3baf6c35')
    lines=['%d %d %d %d'%row for row in zip(fl,fh,cl,ch)]
    lines.extend(requests())
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Adaptive40.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/checked+','/platform:x64','/out:'+str(exe),str(HERE/'Adaptive40.cs')])
        return subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True)
def costs(data=None):
    assert sha256((OLD/'labels39.py').read_bytes()).hexdigest().startswith('a878e44a')
    assert sha256((OLD/'labels39.txt').read_bytes()).hexdigest().startswith('1643d467')
    if data is None:
        p=HERE/'try40.txt'
        assert sha256(p.read_bytes()).hexdigest().startswith('beb96779')
        data=p.read_text()
        if '--replay' in sys.argv:assert replay()==data
    negative=neg()
    print('LD38 analog',*[ceil(negative[v]*A) for v in range(7,14)])
    rqs=list(requests())
    gains={}
    counts=[0,0]
    for a,b in zip(rqs,data.splitlines(),strict=True):
        i,v,j,c,d,*ys=map(int,b.split())
        assert [i,v,j]==list(map(int,a.split()[:3]))
        counts[0]+=c;counts[1]+=d
        for m,n in zip(modes,ys,strict=True):
            gains[i,v,j,m]=F(n,v*R[j]**2*A)
    print("cells,m credits",*counts)
    prev=D.costs((OLD/'labels39.txt').read_text())
    bills={}
    for m in modes:
        p=prev[m]+[10**7]*17
        for i in range(52,137):
            v=max(7,ceil(F(1000,i))-1)
            pre=base(i,v,level(i,v,m),negative)
            ds=[gains.get((i,v,j,m),0) for j in range(1,len(R))]
            val=ceil((pre-sum(ds))*10**6)
            if '--rows' in sys.argv or (m=='M' and i%10==2):print(m,i,v,ceil(pre*10**6),*[int(z*10**6) for z in ds],val,p[i],min(val,p[i]))
            p[i]=min(p[i],val)
        bills[m]=p
    return bills
if __name__=='__main__':
    bills=costs()
    if '--prices' in sys.argv:
        for m in modes:print(m,bills[m])
    print("The second triple in LD39's descent() below is now LD40.")
    if '--short' not in sys.argv:D.descent(bills)