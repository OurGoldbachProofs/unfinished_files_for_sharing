"""R93r-D. Price both orientations, keeping the repository's theorem only on p+2."""
import sys,subprocess
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
assert __debug__
full='--replay' in sys.argv
quick='--short' in sys.argv
sys.argv=sys.argv[:1]
with redirect_stdout(StringIO()):
    from cusp_log import *
from slopes93 import upper7
here=Path(__file__).resolve().parent
sc=10**15
expected=['lower 108163239 63641465561649','upper 80864779 15057215126237',
          '14000 35044461 1799787 5365531340','11200 333634680 73259859 63444389272351',
          '22400 2673565346 588490077 63638015701899']
pins={'Pair93':'a3b3cd0dd10ef390d4365dc0cd8d8da6a6edda2876256be08921242459d15c24',
      'Missing93':'22876c0e9e911ab1eee07d0cc8003506efaa1d34a68f944f42cc90a229e4c6d3',
      'Bend93':'54344c92429a4bc3422350480ef65f761c9e3fabf0d106773a60b2bdf47fb80d',
      'BendFine93':'b948ba3d8805584be1aaf20248a913ff2b4a0ededd4bc6ddb730bd4662241ece'}
for name,pin in pins.items():
    assert sha256((here/(name+'.cs')).read_bytes()).hexdigest()==pin
assert (here/'Bend93.cs').read_text().replace('class Bend93','class BendFine93').replace('K=512','K=1024')==(here/'BendFine93.cs').read_text()
if quick or full:
    for name,parameters,cf,expect in [('Pair93',['$false','$true'],[lower6(1024),upper7(1024)],expected[:2]),
                                       ('Missing93',['14000'],[lower6()],expected[2:3]),
                                       ('Bend93',['11200'],[upper7()],expected[3:4]),
                                       ('BendFine93',['22400'],[upper7(1024)],expected[4:5])]:
        if name=='BendFine93' and not full:break
        cmd="Add-Type -Path ./"+name+".cs -CompilerOptions '/optimize+';"+''.join('['+name+']::Run('+p+',[Console]::ReadLine());' for p in parameters)
        for c in cf:assert c[-1]==0 and all(c[i]>=c[i+1]>=0 for i in range(len(c)-1))
        lines=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,cwd=here,input=''.join(','.join(map(str,c))+'\n' for c in cf)).splitlines()
        print(lines,flush=True)
        assert lines==expect
L2,U2,extra4,coarse,fine=[F(int(x.split()[-1]),sc) for x in expected]
inc=U2-F(14699938849160,sc)
a0=F('.278')
z=(F('.3045')-a0)/(F('.3045')*(1-a0))
mass2=sum(z**n/n for n in range(1,25))
mass3=m3(a0)[0]-m3(b)[1]
assert inc>0 and mass3>0 and 0<z<1
def gain(level,extra=True):
    return L2-F(62838563147526,sc)+level-F('.06294077306485')+(extra4 if extra else 0)
def signed(beta,level=fine,extra=True):
    return net(beta)+gain(level,extra)+inc*(mass2+mass3)
def common(beta,level=fine,extra=True):
    # Keep R74 full triple price above .279 intact: give it no extra u-charge.
    return net(beta)+gain(level,extra)+inc*mass2-(F('.197068543947')-F('.15')-price(b,True,1))-(credit-F('.00034656283065'))
print('pair improvements',show(L2-F(62838563147526,sc)),show(inc),'mass',show(mass2),show(mass3))
for level in [coarse,fine]:
    print('T-lift',show(gain(level)),'T',show(prev['T']+gain(level)))
    for n in [3045,30452,30453,30454,30455,30456,30457,30458,30459,3046,304601,304602,304603,304604,304605,304606]:
        beta='.'+str(n)
        print(beta,show(signed(beta,level)),show(common(beta,level)))
assert gain(fine)>F('.00150551058251')
assert signed('.304605')>F('.00000475')
assert signed('.3046',extra=False)>F('.0000756')
assert common('.30455')>F('.0000297')
assert common('.304551')>F('.0000144')
assert common('.30453',coarse,False)>F('.000135')
assert signed('.30459',coarse,False)>F('.0000346')
print('common .304551',show(common('.304551')),'without extra4',show(common('.304551',extra=False)))

