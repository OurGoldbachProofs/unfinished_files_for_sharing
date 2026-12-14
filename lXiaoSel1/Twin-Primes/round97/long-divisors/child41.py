"""LD41. Adaptive one-step expansion of shifted prime quotient bounds, Python 3.10+."""
from adaptive40 import *
import adaptive40 as old
def requests():
    for i in range(75,143):
        v=max(7,ceil(F(1000,i))-1)
        z=[ceil(S*level(i,v,m)) for m in modes]
        for j in ([1] if i<137 else [1,2,3]):
            yield ' '.join(map(str,[i,v,j,R[j],*z]))
def replay():
    assert sha256((HERE/'Child41.cs').read_bytes()).hexdigest().startswith('074212b6')
    lines=['%d %d %d %d'%row for row in zip(fl,fh,cl,ch)]
    lines.extend(requests())
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Child41.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/checked+','/platform:x64','/out:'+str(exe),str(HERE/'Child41.cs')])
        return subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True)


def atom(i,V):
    # Reciprocal parameter t=j/B, cutoff Y^(1/t).
    B=2000
    h=(599-i)*S*V
    d=(999-i)*B
    hold=uh[min(12*S,h*B//d)]*B
    best=hold
    # For child label r: b <= m/g, c/t <= a/g.
    k=0
    a=(1000-i)*B
    for j in range(B,3*B):
        m=(i+1)*V*j+a;g=1000*V*j
        # At b<1/5 the pulse is not needed. Stop before this cell.
        if 5*m<=g:break
        assert 15*m<4*g
        v=min(g-m,2*g-5*m)
        assert 3*v>=2*g
        k+=fl[min(12*S,v*S//(2*a))]
        best=min(best,(j+1)*uh[min(12*S,h*(j+1)//d)]-k)
    return F(V*(hold-best),A*B)
def costs():
    assert sha256((HERE/'adaptive40.py').read_bytes()).hexdigest().startswith('ccf55e99')
    fn=HERE/'child41.txt'
    assert sha256(fn.read_bytes()).hexdigest().startswith('18de124d')
    data=fn.read_text()
    if '--replay' in sys.argv:
        assert replay()==data
    nt=[0,0,0]; new={}
    for label,line in zip(requests(),data.splitlines(),strict=True):
        i,v,j,c,d,*zs=map(int,line.split())
        u,w,f,r,*_=map(int,label.split())
        assert [i,v,j]==[u,w,f] and len(zs)==4
        nt[0]+=c;nt[1]+=d;nt[2]+=zs[3]
        assert r==R[j]
        new[i,v,j]=zs[:3]
    print('Cells, M credits, jump improvements',*nt)
    # Explicit simultaneous option of LD40 before min with older tables.
    # Reuse its certified positive differences except singleton rows.
    for p,h in ((HERE/'try40.txt','beb96779'),(OLD/'labels39.py','a878e44a'),(OLD/'labels39.txt','1643d467')):
        assert sha256(p.read_bytes()).hexdigest().startswith(h)
    gains={}
    for line in (HERE/'try40.txt').read_text().splitlines():
        i,v,j,c,d,*z=map(int,line.split())
        key=i,v,j
        if key in new:
            assert all(b>=a for a,b in zip(z,new[key],strict=True))
            z=new.pop(key)
        for m,n in zip(modes,z,strict=True):
            gains[i,v,j,m]=F(n,v*R[j]**2*A)
    for (i,v,j),z in new.items():
        assert 137<=i<=142
        for m,n in zip(modes,z,strict=True):
            gains[i,v,j,m]=F(n,v*R[j]**2*A)
    negative=neg()
    prev=D.costs((OLD/'labels39.txt').read_text())
    tables={}
    for m in modes:
        p=prev[m]+[10**7]*23
        for i in range(52,143):
            v=max(7,ceil(F(1000,i))-1)
            pre=base(i,v,level(i,v,m),negative)
            ds=[gains.get((i,v,j,m),0) for j in range(1,len(R))]
            u=atom(i,v)
            p[i]=min(p[i],ceil((pre-u-sum(ds))*10**6))
            if '--rows' in sys.argv or (m=='M' and i%8==0):print(m,i,v,ceil(u*10**6),p[i])
        tables[m]=p
    return tables
if __name__=='__main__':
    bills=costs()
    if '--prices' in sys.argv:
        for m in modes:print(m,bills[m])
    if '--short' not in sys.argv:
        print('Last triple from LD39 descent() below now uses LD41.')
        D.descent(bills)
