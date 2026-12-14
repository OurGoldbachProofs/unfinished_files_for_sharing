"""LD42. Unused triple on the positive quotient axis, Python 3.10+."""
from adaptive40 import *
from child41 import atom
def requests():
    for i in range(52,143):
        v=max(7,ceil(F(1000,i))-1)
        z=[ceil(S*level(i,v,m)) for m in modes]
        for j in [2]:
            yield ' '.join(map(str,[i,v,j,R[j],*z]))
def replay():
    assert sha256((HERE/'Partial42.cs').read_bytes()).hexdigest().startswith('62c0e196')
    lines=['%d %d %d %d'%row for row in zip(fl,fh,cl,ch)]
    lines.extend(requests())
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Partial42.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/checked+','/platform:x64','/out:'+str(exe),str(HERE/'Partial42.cs')])
        return subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True)


def costs():
    for p,h in ((HERE/'adaptive40.py','ccf55e99'),(HERE/'child41.py','18f50c2b'),
             (HERE/'try40.txt','beb96779'),(HERE/'child41.txt','18de124d'),
             (OLD/'labels39.py','a878e44a'),(OLD/'labels39.txt','1643d467')):
        assert sha256(p.read_bytes()).hexdigest().startswith(h)
    fn=HERE/'partial42.txt'
    assert sha256(fn.read_bytes()).hexdigest().startswith('c289c60b')
    data=fn.read_text()
    if '--replay' in sys.argv:assert replay()==data
    table={}
    for name in ('try40.txt','child41.txt'):
        for line in (HERE/name).read_text().splitlines():
            i,v,j,c,d,*zs=map(int,line.split())
            table[i,v,j]=zs[:3]
    nt=[0,0,0]
    for label,line in zip(requests(),data.splitlines(),strict=True):
        i,v,j,c,d,*zs=map(int,line.split())
        u,w,f,r,*_=map(int,label.split())
        assert [i,v,j]==[u,w,f] and j==2 and r==200==R[j] and len(zs)==4
        nt[0]+=c;nt[1]+=d;nt[2]+=zs[3]
        assert all(y>=x for x,y in zip(table[i,v,j],zs[:3],strict=True))
        table[i,v,j]=zs[:3]
    print('Pairs, M credits, composite-price improvements',*nt)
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
        print('Last triple from LD39 descent() below now uses LD42.')
        D.descent(bills)
