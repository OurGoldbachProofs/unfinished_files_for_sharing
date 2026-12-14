"""R94r-D. Reprice the sixth position; no extra simultaneous sixth credit."""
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
    import fifth94 as prev
    import lift94 as b
    from cusp93 import lower6
low=('420 3765849 1867564 3045171304737',
     '840 371170196 311312102 8187434270603',
     '1120 2277349094 2074106696 9965331681725')
high=('840 12254706 11385201 193672380 22184916275625',
      '1680 428477661 421805414 13623938651 28124554775491',
      '2800 5697742101 5670973771 302798079091 30397263557345')
if full or quick:
    a=lower6(256)
    assert len(a)==1025 and a[0]==199221 and a[-1]==0 and all(c>=d>=0 for c,d in zip(a,a[1:]))
for name,results,sha in [
 ('SixLow94',low,'66ea75841e95b3774005f8deb49cbfd9d3d0535312905b4fa2d912fdf696b2a2'),
 ('SixHigh94',high,'7953cc8d39279df60a3999ea14973ebee01e1741b47d68f92848ddbba029c943')]:
    assert sha256((here/(name+'.cs')).read_bytes()).hexdigest()==sha
    if full or quick:
        for row in (results if full else results[:1]):
            R=row.split()[0]
            cmd="Add-Type -Path ./"+name+".cs -CompilerOptions '/optimize+';["+name+"]::Run("+R+",[Console]::ReadLine())"
            actual=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,input=','.join(map(str,a))+'\n',cwd=here).strip()
            print(actual,flush=True)
            assert actual==row
def add6(i=-1):
    v=sum(int(t[i].split()[-1]) for t in [low,high])
    return F(v,5*10**15)-F(15409688529763,15*10**15)-F(10171986714873,2*10**15)
def T(i=-1):
    return prev.T()+add6(i)
def signed(beta,i=-1):
    return prev.signed(beta)+add6(i)
def common(beta,i=-1):
    return prev.common(beta)+add6(i)
for i in range(3):
    print('i',i, 'increment',b.show(add6(i)), 'T', b.show(T(i)), '.3045',b.show(signed('.3045',i)),flush=True)
    for fn in (signed,common):
       a,beta=304600,305000
       while beta-a>1:
           m=(a+beta)//2
           if fn('.'+str(m),i)>0:a=m
           else:beta=m
       for j in [a-1,a,a+1]:
           print(fn.__name__,j,b.show(fn('.'+str(j),i)))
assert add6()>F('.00195921312172')
assert T()>F('.92348436457206')
assert signed('.304968')>F('.00000340') and common('.304914')>F('.00001253')
assert signed('.3045')-F('3.207105388')/450>F('.00001595')
assert signed('.304915',1)>F('.00000150') and common('.304861',1)>F('.00001070')
