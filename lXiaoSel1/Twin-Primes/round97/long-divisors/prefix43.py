"""LD43. Prefix branching with exact integer verification, Python 3.10+."""
from adaptive40 import *
import child41
assert __debug__
def read(name,sha):
    fn=HERE/name
    assert sha256(fn.read_bytes()).hexdigest().startswith(sha)
    return fn.read_text()

def compile43(cls,sha,payload=''):
    read(cls+'.cs',sha)
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/(cls+'.exe')
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/checked+','/platform:x64','/out:'+str(exe),str(HERE/(cls+'.cs'))])
        return subprocess.check_output([str(exe)],input=payload,text=True)

def requests(rows):
    for row in rows:
        i,H,*vals=map(int,row.split())
        v=max(7,999//i)
        assert len(vals)==281 and 600<=H<=622
        assert all(t==0 or 570<=t<=622 for t in vals[:-1])
        yield ' '.join(map(str,[i,v,1,R[1],*[ceil(S*level(i,v,m)) for m in modes],*vals]))

def raw():
    folder=read('raised43.txt','bb6e4a2d')
    gain=read('gain43.txt','67458262')
    rows=folder.splitlines()
    if '--replay' in sys.argv or '--prefix' in sys.argv:
        assert compile43('Prefix43','2b5f5111')==folder
    if '--replay' in sys.argv or '--gain' in sys.argv:
        lines=['%d %d %d %d'%row for row in zip(fl,fh,cl,ch)]
        lines.extend(requests(rows))
        assert compile43('Gain43','1a0c7064','\n'.join(lines)+'\n')==gain
    return rows,gain.splitlines()

def atom(i,V,unit):
    # Reciprocal parameter t=j/B, cutoff Y^(1/t).
    B=2000
    h=(599-i)*S*V
    d=(999-i)*B
    hold=uh[min(12*S,h*B//d)]*B
    h=(unit-i-1)*S*V
    best=uh[min(12*S,h*B//d)]*B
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
    assert sha256((HERE/'child41.py').read_bytes()).hexdigest().startswith('18f50c2b')
    assert sha256((OLD/'labels39.py').read_bytes()).hexdigest().startswith('a878e44a')
    assert sha256((OLD/'labels39.txt').read_bytes()).hexdigest().startswith('1643d467')
    table={}
    for name,sha in (('try40.txt','beb96779'),('child41.txt','18de124d'),('partial42.txt','c289c60b')):
        for line in read(name,sha).splitlines():
            i,v,j,c,d,*zs=map(int,line.split())
            table[i,v,j]=zs[:3]
    rows,lines=raw()
    units={};stats=[0]*5
    for t,row,order,line in zip(range(52,143),rows,requests(rows),lines,strict=True):
        i,v,j,c,d,*zs=map(int,line.split())
        u,U,*gr=map(int,row.split())
        w,v0,t0,mesh,*_=map(int,order.split())
        assert i==u==w==t and v==v0 and j==t0==1 and mesh==R[1]==3200 and len(zs)==5
        units[i]=U
        stats[0]+=gr[-1];stats[1]+=int(U>600)
        stats[2]+=c;stats[3]+=d;stats[4]+=zs[4]
        assert all(y>=x for x,y in zip(table[i,v,j],zs[:3],strict=True))
        table[i,v,j]=zs[:3]
    print('Recursions; atom raised; singleton cells; M credits; direct raises',*stats)
    gains={(i,v,j,m):F(n,v*R[j]**2*A) for (i,v,j),zs in table.items() for m,n in zip(modes,zs,strict=True)}
    negative=neg()
    prev=D.costs((OLD/'labels39.txt').read_text())
    tables={}
    for m in modes:
        p=prev[m]+[10**7]*23
        for i in range(52,143):
            v=max(7,ceil(F(1000,i))-1)
            pre=base(i,v,level(i,v,m),negative)
            ds=[gains.get((i,v,j,m),0) for j in range(1,len(R))]
            u=max(atom(i,v,units[i]),child41.atom(i,v))
            p[i]=min(p[i],ceil((pre-u-sum(ds))*10**6))
            if '--rows' in sys.argv or (m=='M' and i%8==0):print(m,i,v,ceil(u*10**6),p[i])
        tables[m]=p
    return tables
if __name__=='__main__':
    bills=costs()
    if '--prices' in sys.argv:
        for m in modes:print(m,bills[m])
    if '--short' not in sys.argv:
        print('Last triple from LD39 descent() below now uses LD43.')
        D.descent(bills)
