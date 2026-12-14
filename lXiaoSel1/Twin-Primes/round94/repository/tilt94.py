"""R94r-E. Change the measure restoration, never charge the old and new tickets together."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import contextlib,io,subprocess,sys
assert __debug__
quick='--short' in sys.argv
full='--replay' in sys.argv
sys.argv=sys.argv[:1]
here=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    import sixth94 as p
    from cusp93 import lower6
    from slopes93 import upper7
show=p.b.show
rows=[
 ('BendTilt94',2048,'f8a11d48d3eb3a32b1ff2145c16751eb13c56d8dac5f13198c071041deb2039f',
  '5600 41563945 9082425 63235979107117',
  '28000 5223559644 1150338002 63707945366990'),
 ('FourTilt94',-512,'1b4191186b697cc7c221a5dec75f307a07033963051c51ab8c4ec271d7388289',
  '1400 25220092 25095770 208669170137728',
  '4200 2102180526 2101665063 220454421947675'),
 ('LFiveTilt94',512,'6a96efd797d8b8b76372b0332d23080684749557c2f87d684a10af7d8a3c5ae5',
  '560 4925635 4155567 36154754300634',
  '1680 1451653429 1430103408 53380563085249'),
 ('HFiveTilt94',512,'07c94bffa5f5dca1195d30bd9dd46bc823801dc4284a4fc20b7cef4e62520e51',
  '1400 8928768 8802083 260729593 57183916701126',
  '5600 2392610818 2391397779 281194411317 62849160433458'),
 ('LSixTilt94',-256,'4cb68c92c08757ae3ff60445df34c3ea36f90b6037d2af00859bc300cf4f6ea4',
  '420 3765849 1867564 3216832555167',
  '1120 2277349094 2074106696 10300316504528'),
 ('HSixTilt94',-256,'be317939d1a83e061ec3c2762f57dba1bac61a8a9fd3883e7bc9ba5e3f9f7d1f',
  '840 12254706 11385201 193672380 23354443910761',
  '2800 5697742101 5670973771 302798079091 30939956659097')]
cache={}
for name,K,sha,small,large in rows:
    assert sha256((here/(name+'.cs')).read_bytes()).hexdigest()==sha
    if full or quick:
        if K not in cache:
            cache[K]=(upper7(K) if K>0 else lower6(-K))
        a=cache[K]
        assert len(a)==4*abs(K)+1+(K>0) and a[-1]==0 and all(c>=d>=0 for c,d in zip(a,a[1:]))
        for row in ([small,large] if full else [small]):
            cmd="Add-Type -Path ./"+name+".cs -CompilerOptions '/optimize+';["+name+"]::Run("+row.split()[0]+",[Console]::ReadLine())"
            actual=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,input=','.join(map(str,a))+'\n',cwd=here).strip()
            print(name,actual,flush=True)
            assert actual==row
old=(63638015701899,219323938133339,52479730811977,62462522103893,9965331681725,30397263557345)
delta=[F((int(row[-1].split()[-1])-prior)*scale,10**16) for row,prior,scale in zip(rows,old,(10,1,1,1,2,2))]
assert min(delta)>0
inc=sum(delta)
def T():return p.T()+inc
def signed(beta):return p.signed(beta)+inc
def common(beta):return p.common(beta)+inc
print('component savings',*[show(t) for t in delta])
print('increment', show(inc), 'T',show(T()))
for fn in [signed,common]:
    lo,hi=304900,305050
    while hi-lo>1:
        mid=(lo+hi)//2
        if fn('.'+str(mid))>0:lo=mid
        else:hi=mid
    for j in sorted({304500,305000,lo-1,lo,hi}):
        print(fn.__name__,j,show(fn('.'+str(j))),flush=True)
assert inc==F(4872606917193,10**16)
assert T()>F('.92397162526378')
assert signed('.305')>F('.00000272') and common('.304946')>F('.00001180')
assert signed('.3045')-F('3.207105388')/421>F('.00001229')

