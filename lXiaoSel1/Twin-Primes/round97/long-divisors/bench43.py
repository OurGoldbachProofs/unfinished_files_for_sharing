"""LD41. Adaptive one-step expansion of shifted prime quotient bounds, Python 3.10+."""
from adaptive40 import *
import adaptive40 as old
def requests():
    for row in Path(sys.argv[1]).read_text().splitlines():
        i,U,*r=map(int,row.split())
        v=max(7,ceil(F(1000,i))-1)
        z=[ceil(S*level(i,v,m)) for m in modes]
        for j in [1]:
            yield ' '.join(map(str,[i,v,j,R[j],*z,*r]))
def replay():
    lines=['%d %d %d %d'%row for row in zip(fl,fh,cl,ch)]
    lines.extend(requests())
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'Bench43.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/checked+','/platform:x64','/out:'+str(exe),str(HERE/'Bench43.cs')])
        return subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True)



print(replay(),end='')
