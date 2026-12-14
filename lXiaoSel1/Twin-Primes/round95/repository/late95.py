"""R95r-B. Missing odd cubic; Python receipts and optional integral replay."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import contextlib,io,sys,subprocess
assert __debug__
here=Path(__file__).resolve().parent
full='--replay' in sys.argv
short='--short' in sys.argv
sys.argv=sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):import slice95 as a
assert sha256(Path(a.__file__).read_bytes()).hexdigest().startswith("ef9516db")
assert sha256((here/'Late95.cs').read_bytes()).hexdigest()=='148a73b132357cfbfbbc66efa281b7c56993b8c2fea8d5aa81fbc2e6daadfc27'
data="""600 61035 168505216 0 0 0 0 0 166820975 0 1683519 0 722 0 0 0 0 0 0
1200 895889 475135247 0 0 0 0 0 453869297 0 20947095 0 317826 0 1029 0 0 0 0
2400 9239180 754797541 0 0 0 0 0 700605245 0 52274454 0 1884081 0 33552 0 209 0 0
4200 54085736 911465613 0 0 0 0 0 834758033 0 73208250 0 3405604 0 92608 0 1118 0 0
6000 161928818 982718973 0 0 0 0 0 893878991 0 84366630 0 4339052 0 132359 0 1941 0 0
8400 449415144 1032276739 0 0 0 0 0 935125357 0 91970937 0 5013918 0 163986 0 2541 0 0""".splitlines()
show=a.show
if full or short: up=a.p.upper7(256)
for row in data:
    R,hit,value,*v=map(int,row.split())
    assert sum(v)==value and len(v)==16 and not any(t for i,t in enumerate(v) if i<5 or i%2==0)
    if full or (short and R<=2400):
        cmd=f"Add-Type -Path ./Late95.cs -CompilerOptions '/optimize+';[Late95]::Run({R},[Console]::ReadLine())"
        run=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,input=','.join(map(str,up))+'\n',cwd=here).strip()
        print(run,flush=True)
        assert run==row
    print(R,show(F(value,10**13)))
gain=F(value,10**13)
def common(beta):return a.common(beta)+gain
def signed(beta):return a.signed(beta)+gain
def T():return a.T()+gain
print('T',show(T()))
for f,k in [(common,305061),(signed,305114)]:
    for i in [k,k+1]:print(f.__name__,i,show(f('.'+str(i))))
assert T()>F('.92571983546658')
assert common('.305061')>F('.00000657')
assert signed('.305114')>F('.00001295')
