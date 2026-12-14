"""LD39. Binned lower and upper upgrades of signed quotient cells. Python 3.10+."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys, tempfile, subprocess, os
HERE=Path(__file__).resolve().parent
LIT=HERE.parent/'literature'
sys.path.insert(0,str(LIT))
assert __debug__ and sha256((LIT/'directional.py').read_bytes()).hexdigest().startswith('9355fb0c')
import directional as D
from directional import ceil,g0,N,Q,coef,g,fac
S=4000
A=10**12
R=[0,2000,180,30,11,7]
modes=('M','I','II')
def degree(i):return max(14,ceil(F(1000,i))-1)
def level(i,V,mode):
    X=F(i+1,1000)
    if mode=='II':
        delta=F('.0333')
        assert 16*delta+91*max(2*delta,X)<F('12.5') and delta<F(1,30)
    elif i>=99:
        delta=0
    else:
        k=19 if mode=='M' else 17
        delta=min(F(1,2*k+4),(F('.5')-5*X)/7,(F('.5')-X)/k)-F('.00001')
        w=max(X,2*delta)
        assert 7*delta+5*w<F('.5') and k*delta+w<F('.5') and delta>0
    t=(delta-X/2)*V/(1-X)
    assert t>-1 and V>=14 and i*(V+1)>=1000
    return t
def base(v,d0):
    # L5 (4), extended to absolute BV (delta=0)
    U=F(v,2); a=F(1,v)
    d=d0*N//1
    atom=U**2*g0[min(16*N,min(U,U+d0)*N//1)]/Q
    T=0
    for i,(w,r) in enumerate(coef[v]):
        j=max(0,min(16*N,2*i,i+d))
        G=g[j]; O=min(G,62*Q//1000)
        T+=(i+1)**2*(w*G+r*O)
    return 4-8*a+4*a*F('.562')*F(3,fac(U//1))+8*a*(atom+F(T,2000*N**3*Q)+F(22,fac(12)))+D.negative[v]
def lower(s):
    if s<=2*S:return 0,0
    # atanh via Q=1e18. q_j = floor(q_{j-1} z^2)
    B=10**18
    n=s-2*S
    q=B*n//s
    t=0
    for j in range(36):
        t+=q//(2*j+1)
        q=q*n*n//(s*s)
    return t*4*S*A//(s*B),-(-(t+100)*4*S*A//(s*B))
def requests():
    for i in range(30,120):
        v=degree(i)
        z=[ceil(S*level(i,v,m)) for m in modes]
        for j,r in enumerate(R[1:],1):
            yield ' '.join(map(str,[i,v,j,r,*z]))
def replay():
    assert sha256((HERE/'Labels39.cs').read_bytes()).hexdigest().startswith('4a8aa21e')
    lines=['%d %d'%lower(s) for s in range(4*S+1)]
    lines.extend(requests())
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Labels39.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/platform:x64','/out:'+str(exe),str(HERE/'Labels39.cs')])
        return subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True)
def costs(data):
    bills={m:D.costs(m)+[10**7]*(120-len0) for m,len0 in zip(modes,(74,74,84))}
    rqs=list(requests())
    gains={}
    counts=[0,0]
    for a,b in zip(rqs,data.splitlines(),strict=True):
        i,v,j,c,d,*ys=map(int,b.split())
        assert [i,v,j]==list(map(int,a.split()[:3]))
        counts[0]+=c;counts[1]+=d
        for m,n in zip(modes,ys,strict=True):
            gains[i,j,m]=F(n,v*R[j]**2*A)
    print("cells,m credits",*counts)
    for m,cost in bills.items():
        assert len(cost)==120
        for i in range(30,120):
            v=degree(i)
            pre=base(v,level(i,v,m))
            ds=[gains[i,j,m] for j in range(1,len(R))]
            val=ceil((pre-sum(ds))*10**6)
            if '--rows' in sys.argv or (m=='M' and i%6==2):print(m,i,v,ceil(pre*10**6),*[int(z*10**6) for z in ds],val)
            cost[i]=min(cost[i],val)
    return bills
def descent(latest):
    folder=HERE.parents[1]/'community'/'batch32'
    assert sha256((folder/'descent_check.py').read_bytes()).hexdigest().startswith('340e4cef')
    sys.path.insert(0,str(folder))
    import descent_check as c
    N,H=c.N,c.H
    cuts=(75,60,55,50,45,40)
    # R96-L5 floor, LD39 envelope, then optional extended price
    old={m:D.costs(m) for m in modes}
    recipes=[old[m] for m in modes]+[latest[m] for m in modes]
    bills={v:[0]*len(recipes) for v in cuts}
    last=[0]*len(recipes)
    for i in range(N//75,N//7):
        a,b,m0,m1,*_=c.ab(i)
        n0,n1=c.central(i,b)
        v0,v1=c.moving(i)
        A=n0+v0+m0; B1=n1+v1+m1
        opts={l:c.ceilQ(A-l*B1+c.tail(i,l)) for l in (F(0),F('.54'),F('.55'),F('.56'))}
        j=1000*i//N
        for r,rec in enumerate(recipes):
            price=opts[0]
            if j<len(rec):
                price=min(v+l*F(rec[j],10**6) for l,v in opts.items())
                if price<opts[0]:last[r]=j
            value=ceil(price*H)
            for cut in cuts:
                if i>=N//cut:bills[cut][r]+=value
    print('last nonzero marked millistrip',*last)
    print('cut: L5 M,I,II -> LD39 M,I,II ; upper grid units 1e-10')
    for v,vals in bills.items():
        z=[ceil(F(4*y,N*H)*10**10) for y in vals]
        print(v,*z)
if __name__=='__main__':
    p=HERE/'labels39.txt'
    assert sha256(p.read_bytes()).hexdigest().startswith('1643d467')
    data=p.read_text().replace('\r\n','\n')
    if '--replay' in sys.argv: assert data==replay()
    bills=costs(data)
    if '--prices' in sys.argv:
        for m in modes:print(m,bills[m])
    if '--short' not in sys.argv:descent(bills)