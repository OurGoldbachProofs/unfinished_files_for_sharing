"""R94r-C. Reprice the fifth position; no extra simultaneous fifth credit."""
import contextlib,io,sys,subprocess
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
assert __debug__
quick='--short' in sys.argv
full='--replay' in sys.argv
sys.argv=sys.argv[:1]
here=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    import lift94 as b
    from slopes93 import upper7
low=('560 4925635 4155567 34661078575513',
     '1120 182870159 176281479 47854951626394',
     '1680 1451653429 1430103408 52479730811977')
high=('1400 8928768 8802083 260729593 55881107408811',
      '4200 753300731 752444615 66349508845 61769583911534',
      '5600 2392610818 2391397779 281194411317 62462522103893')
if full or quick:
    a=upper7(512)
    assert len(a)==2050 and a[0]==100000 and a[-1]==0 and all(c>=d>=0 for c,d in zip(a,a[1:]))
for name,results,sha in [
 ('FifthLow94',low,'65986ef27cdcfc0098dd8e0e3dc90a46cc49fe3487b0ee1435b8bc63d2ac15b1'),
 ('FifthHigh94',high,'c1c152c7ebe8c5ab357f0f9b68037bcf72d530c642ca12f2d1c36933c5ef9d9e')]:
    assert sha256((here/(name+'.cs')).read_bytes()).hexdigest()==sha
    if full or quick:
        for row in (results if full else results[:1]):
            R=row.split()[0]
            cmd="Add-Type -Path ./"+name+".cs -CompilerOptions '/optimize+';["+name+"]::Run("+R+",[Console]::ReadLine())"
            actual=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,input=','.join(map(str,a))+'\n',cwd=here).strip()
            print(actual,flush=True)
            assert actual==row
def add5(i=-1):
    v=sum(int(t[i].split()[-1]) for t in [low,high])
    return F(v,10**16)-F(12096880298734,3*10**15)-F(11720989572750,2*10**15)
def T(i=-1):
    return b.prev['T']+b.gain(b.fine)+b.add4()+add5(i)
def signed(beta,i=-1):
    return b.signed(beta)+b.add4()+add5(i)
def common(beta,i=-1):
    return b.common(beta)+b.add4()+add5(i)
for i in range(3):
    print('i',i, 'increment',b.show(add5(i)), 'T', b.show(T(i)), '.3045',b.show(signed('.3045',i)),flush=True)
    for fn in (signed,common):
       a,beta=304600,304900
       while beta-a>1:
           m=(a+beta)//2
           if fn('.'+str(m),i)>0:a=m
           else:beta=m
       for j in [a-1,a,a+1]:
           print(fn.__name__,j,b.show(fn('.'+str(j),i)))
assert T()>F('.92152515145034')
assert add5()>F('.00160143707230')
assert signed('.304839')>F('.00001150')
assert common('.304786')>F('.00000557')
assert signed('.3045')>F('.00518364779969')
assert signed('.3045')-F('3.207105388')/620>F('.00001089')
assert signed('.304804',1)>F('.00001357') and common('.304751',1)>F('.00000770')
