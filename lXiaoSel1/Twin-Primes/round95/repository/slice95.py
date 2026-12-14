"""R95r-A. Paper R94r-E ledger with a complete replacement of R75's rolling term."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import contextlib,io,subprocess,sys
assert __debug__
quick='--short' in sys.argv
middle='--middle' in sys.argv
full='--replay' in sys.argv
sys.argv=sys.argv[:1]
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/'round94'/'repository'))
with contextlib.redirect_stdout(io.StringIO()):
    import tilt94 as p
show=p.show
assert sha256((Path(p.__file__)).read_bytes()).hexdigest().startswith('337884519270')
old=F('.0025161052566')
safe="""600 4 13932205999 0 0 0 0 0 9244819537 3384025587 1043092260 204154744 51456741 3851114 779132 22907 3926 47 4 0
2400 8 30645564010 0 0 0 0 0 15702430253 9017320432 3385090410 1672813528 601689070 193727024 59976387 9660436 2577704 222213 53815 2738
4200 10 34670577346 0 0 0 0 0 16894098371 10336272270 3966741837 2218243952 819366120 313957155 96982612 19268988 4961706 550019 125720 8596""".splitlines()
main="""600 4 15274994184 0 0 0 0 0 9244819537 4616040213 1043092260 311808508 51456741 6946509 779132 47244 3926 110 4 0
1200 6 25563864051 0 0 0 0 0 13208438222 8511125190 2318492859 1150378604 276813714 80753163 15333748 2165253 335024 24887 3261 126
2400 8 33708827686 0 0 0 0 0 15702430253 11515274191 3385090410 2168971260 601689070 259354411 59976387 13105783 2577704 300742 53815 3660
4200 10 38161685725 0 0 0 0 0 16894098371 13108346033 3966741837 2835595702 819366120 409617942 96982612 25131469 4961706 707410 125720 10803
6000 10 40216131481 0 0 0 0 0 17395289648 13826263293 4225565383 3171503704 930580086 504184918 120229172 34473079 6756377 1079207 188325 18289
8400 12 41610877855 0 0 0 0 0 17734723314 14308961854 4405426406 3403657638 1006570421 566758225 134815148 40539155 7847298 1328462 226683 23251""".splitlines()
if quick or full or middle:
    up=p.upper7(256)
    dn=p.lower6(256)
    assert len(up)==1026 and len(dn)==1025
    assert all(i>=j>=0 for t in (up,dn) for i,j in zip(t,t[1:]))
for tag,certs,sha in [
 ('Slice95Safe',safe,'1bb04cdee0ecff40d95cfba3575e3db310875408f2e3470fd322f3b37c51e867'),
 ('Slice95',main,'ff75a4c08279431d017bdabf347cad6609abebeb22d8c341b617bd597ab8fdca')]:
    assert sha256((here/(tag+'.cs')).read_bytes()).hexdigest()==sha
    for line in certs:
        R,block,total,*nums=map(int,line.split())
        assert nums[:5]==[0]*5 and len(nums)==17 and total==sum(nums)
        if full or (quick and R<=1200) or (middle and R<=4200):
            cmd=f"Add-Type -Path ./{tag}.cs -CompilerOptions '/optimize+';[{tag}]::Run({R},{block},[Console]::ReadLine(),[Console]::ReadLine())"
            s=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,input=','.join(map(str,up))+'\n'+','.join(map(str,dn))+'\n',cwd=here).strip()
            print(tag,s,flush=True)
            assert line==s
        print(R,show(F(total,10**13)),show(p.common('.305')-old+F(total,10**13)))
def gain(row):return F(int(row.split()[2]),10**13)-old
def T():return p.T()+gain(main[-1])
def signed(beta):return p.signed(beta)+gain(main[-1])
def common(beta):return p.common(beta)+gain(main[-1])
print('full increment',show(gain(main[-1])), 'T',show(T()), 'safe .305',show(p.common('.305')+gain(safe[-1])))
for fn in [signed,common]:
    lo,hi=305000,305200
    while hi-lo>1:
        mid=(lo+hi)//2
        if fn('.'+str(mid))>0:lo=mid
        else:hi=mid
    for j in sorted({304500,305000,lo-1,lo,hi}):
        print(fn.__name__,j,show(fn('.'+str(j))),flush=True)
assert T()>F('.92561660779268')
assert signed('.305108')>F('.00000118') and common('.305054')>F('.00001006')
assert p.common('.305')+gain(safe[-1])>F('.00013933')
assert p.p.common('.305')+gain(main[3])>F('.00000118')
assert signed('.3045')-F('3.207105388')/346>F('.0000058')

