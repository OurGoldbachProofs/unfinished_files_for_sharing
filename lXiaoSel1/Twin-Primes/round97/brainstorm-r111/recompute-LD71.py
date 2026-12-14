"""Independent LD71 sum using fixed L48 data. Run py -3 -B recompute-LD71.py."""
from pathlib import Path
import sys, os, runpy, subprocess, tempfile
from collections import defaultdict
from recompute111 import K, F, Z, sha256, Profile, masses, printq, ceil
here=Path(__file__).resolve().parent
readb=runpy.run_path(str(here/'recompute-L48.py'))['btable']
U=10**9

def tables():
    g=Profile(masses()).at(400)
    def G(k):return (Z,Z) if k==400 else g(k)
    for k in range(401):
        l,h=G(k)
        a,b=G(400-k)
        # f(s)+f(1-s), including crossing straddles of .48 and .52
        yield (2*Z-h-b)*U//Z,ceil((2*Z-l-a)*U,Z)
    data=readb()
    assert sha256(str(sorted(data.items())).encode()).hexdigest()=='a41903ebca132469d0bcef09877af1dd9e5c60605d48bea36a3ed15eb3107924'
    f=defaultdict(lambda: [0]*17)
    # Each fine time bin has length 1/1000, and 5c/1000 is always a grid point.
    for (k,i,j),w in data.items():
        for c in range(k//5+1):
            f[i,j][c]+=w
    for i in range(1,25):
        for j in range(i,25):
            rows=[f[min(x,y),max(x,y)] for x in range(5*i,5*i+5) for y in range(5*j,5*j+5)]
            for c in range(17):
                a=[row[c] for row in rows]
                if c>=13:assert max(a)==0
                yield 60*min(a),60*max(a)

def run():
    src=here/'recompute-LD71.cs'
    inputs=''.join(str(a)+' '+str(b)+'\n' for a,b in tables())
    print('integer envelope data',sha256(inputs.encode()).hexdigest())
    cc=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
    with tempfile.TemporaryDirectory() as scratch:
        binary=Path(scratch)/'R111check.exe'
        subprocess.run([str(cc),'/nologo','/checked+','/optimize+','/platform:x64','/out:'+str(binary),str(src)],check=True)
        ans=subprocess.run([str(binary)],input=inputs,text=True,stdout=subprocess.PIPE,check=True).stdout
    print(ans)
    cells,hit,total=map(int,ans.splitlines()[0].split())
    assert cells==3560070
    saving=K*F(total,10**15)
    print('KJ6 lower',printq(saving),'target?',saving>=F(1639257874384,10**14))
    for cap in [F(475196507609854,10**14),F(474751390877154,10**14)]:
        print('cap up (exact L48 rounded-up input)',printq(cap-saving,False,14))

if __name__=='__main__':
    run()
