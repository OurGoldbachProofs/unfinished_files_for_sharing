"""R94r-A. Reprice exactly the legacy R72c+R73 fourth term, before Early §3."""
import contextlib,io,sys,subprocess
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
assert __debug__
quick='--short' in sys.argv
full='--replay' in sys.argv
sys.argv=sys.argv[:1]
here94=Path(__file__).resolve().parent
sys.path.insert(0,str(here94.parent.parent/'round93'/'repository'))
with contextlib.redirect_stdout(io.StringIO()):
    from early93 import *

expected94={1400:'1400 25220092 25095770 205614850350302',
            2800:'2800 412339198 411967807 216048872459257',
            4200:'4200 2102180526 2101665063 219323938133339'}
assert sha256((here94/'Lift94.cs').read_bytes()).hexdigest()=='ad99303cebc1e86930abdd7681c5217c53b05ab498184c5592a34fb198d0257f'
if full or quick:
    a=lower6(512)
    assert len(a)==2049 and a[0]==199609 and a[-1]==0 and all(c>=d>=0 for c,d in zip(a,a[1:]))
    for R in expected94:
        if not full and R>1400:break
        cmd="Add-Type -Path ./Lift94.cs -CompilerOptions '/optimize+';[Lift94]::Run("+str(R)+",[Console]::ReadLine())"
        row=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,input=','.join(map(str,a))+'\n',cwd=here94).strip()
        print(row,flush=True)
        assert row==expected94[R]
def add4(R=4200):
    return F(int(expected94[R].split()[-1]),10**16)-F('.018552215675486')-F('.001405067302318')
for R,ends in [(1400,(304644,304590)),(2800,(304712,304659)),(4200,(304734,304680))]:
    t=prev['T']+gain(fine)+add4(R)
    print('R',R, 'increment',show(add4(R)), 'T', show(t),flush=True)
    for n in ends:
        for k in range(n-3,n+4):
            beta='.'+str(k)
            print(beta,show(signed(beta)+add4(R)),show(common(beta)+add4(R)))
assert add4()>F('.00197511083552')
assert prev['T']+gain(fine)+add4()>F('.91992371437803')
assert signed('.304734')+add4()>F('.00001171')
assert common('.304681')+add4()>F('.00000593')
assert signed('.304644')+add4(1400)>F('.0000138')
assert common('.304591')+add4(1400)>F('.0000082')
