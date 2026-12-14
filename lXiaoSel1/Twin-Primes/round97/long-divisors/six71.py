"""LD71 six-factor directed sum. Python support card generation + checked x64 C#.
Use py -3 -B six71.py --replay for full price; pass a separate mesh number to experiment.
"""
from tag68 import F,K,u,v,c,curve,aa,down,up,err
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import io,runpy,contextlib,sys,subprocess,tempfile,os
here=Path(__file__).resolve().parent
pair=here.parent/'literature/pair-square97.py'
for file,h0 in [(pair,'fea3cede'),(here/'Six71.cs','01382263'),(here/'tag68.py','7cd17236')]:
    assert sha256(file.read_bytes()).hexdigest().startswith(h0)
M=10**6; S=60*M
assert c*S==29797500
def cards(n):
    assert 40<=n<=400 and n%40==0
    a=n//8
    def tag(i): return aa[40*i//n] if i<n//4 else 0
    B=[(tag(i),tag(i)) for i in range(n+1)]
    T=[(min(tag(i) for i in range(r-5,r)),max(tag(i) for i in range(r-5,r))) if r>=5 else (0,0) for r in range(n+1)]
    deck=sorted(set(B+T))
    yield n,len(deck)
    yield tuple(deck.index(x) for x in B)
    yield tuple(deck.index(x) for x in T)
    G=curve()[1]
    @lru_cache(None)
    def r(t):
        w=F(10000*t,2*n);i=down(w)
        return F(0) if i>=4800 else 1-G[i]-(G[i+1]-G[i])*(w-i)
    @lru_cache(None)
    def q(t,w):
        x=F(t,2*n)
        return (u-v)*max(0,F(1,8)-x)+(v-F(w,1000))*max(0,F(1,4)-x)
    def line(k,j,axis,lo=0,hi=0):
        def val(t):
            if axis==0:return M*(r(t)+r(2*n-t))
            return M*(q(t,lo)+q(2*n-t,lo))
        a,b=up(val(2*k)),up(val(2*(k+j)))
        mid=down(val(2*k+j))
        shift=1 if axis==0 else 0
        diff=up(F(M*(hi-lo),1000*n)*max(0,n//4-k,k+j-3*n//4))
        e=a+b-2*(mid-shift)+diff
        assert e>=0 and 60*(b-a)%j==0
        row=(60*(a-e),60*a,60*(b-a)//j)
        if j%2:return -row[1],-row[0],-row[2]
        return row
    for lo,hi in deck:
        for j in range(1,6):
            for k in range(n-j+1):
                yield line(k,j,0)+line(k,j,1,lo,hi)
    with contextlib.redirect_stdout(io.StringIO()):
        table=runpy.run_path(str(pair))['lookup']
    assert all(k<63 for row in table.values() for k,w in row)
    Z=(n+15)//16
    def fine(i):return range(1000*i//n,(1000*(i+1)+n-1)//n)
    def bj(x,y):
        values=table.get((min(x,y),max(x,y)),[])
        # prefix tail scaled by 1000*10**6*n
        z=[0]*(Z+4)
        for k,w in values:
            t=(k+1)*n
            h=0
            while t>0:
                z[h]+=w*min(n,t)
                h+=1;t-=1000
        assert not any(z[Z:])
        return z
    for i in range(1,a):
        for j in range(i,a):
            cols=list(zip(*(bj(x,y) for x in fine(i) for y in fine(j))))
            yield tuple(3*min(z)//(50*n) for z in cols)
            yield tuple((3*max(z)+50*n-1)//(50*n) for z in cols)
def replay(n):
    lines=[' '.join(map(str,row)) for row in cards(n)]
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Six71.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/checked+','/platform:x64','/out:'+str(exe),str(here/'Six71.cs')])
        out=subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True)
    return tuple(map(int,out.split()))
N=200
record=(3560070,2334287,2573425,5054274412205,2009842,2934251758347,859156,2833632530627,1452527,4462514349312)
def main():
    n=next((int(x) for x in sys.argv[1:] if x.isdigit()),N)
    data=replay(n) if n!=N or '--replay' in sys.argv or record is None else record
    print('mesh; cells all/pairs; hits/credit all, pairs, >=.125 third, >=.20 sum',n,data)
    if n==N and record:assert record==data
    p=K*data[3]/10**15
    print('K J6, caps at 1e14',down(p*10**14),*[up((F(i,10**14)-p)*10**14) for i in (475196507609854,474751390877154)])
if __name__=='__main__':main()