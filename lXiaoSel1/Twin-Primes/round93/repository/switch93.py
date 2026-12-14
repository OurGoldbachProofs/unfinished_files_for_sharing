"""R93r-B. Reproduce third-mark gain for exactly the additional 278/1000 bin."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import subprocess,sys
def lowerTail(K,m=100000):
    def log(t,up=False):
        y=(t-1)/(t+1)
        return 2*sum(y**(2*j+1)/(2*j+1) for j in range(22))+(2*y**45/(45*(1-y*y)) if up else 0)
    def price(i):
        x=2+F(i,K)
        a=log(x/2)
        lower=2*a+4/x-2+F(2,3)*(a+6/x-6/x**2+F(8,3)/x**3-F(11,6))
        s=x+2
        return max(0,int(m*(s/(s-1)-log(s-1,True)+(s/(s-1)-(s-4)/6)*lower)))
    c=[int(m*(1+1/(1+F(i,K))-log(1+F(i,K),True))) for i in range(1,2*K+1)]+[price(i) for i in range(1,K+1)]+[0]
    for i in range(1,len(c)):
        c[i]=min(c[i-1],c[i])
    return c

third=83944610933623
if '--replay' in sys.argv:
    grid=Path(__file__).resolve().parents[2]/'round74/lead'
    assert sha256((grid/'Selector74.cs').read_bytes()).hexdigest()=='29ad25f47101b28834cb9b771fd449a645871b094bfd645cbddb7d33c5b5c3df'
    c=lowerTail(128,10000)
    assert all(c[i]>=c[i+1]>=0 for i in range(384))
    cmd="Add-Type -Path ./Selector74.cs -CompilerOptions '/optimize+'; [Selector74]::Check(8000,278,279,1,[Console]::ReadLine())"
    res=subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],cwd=grid,text=True,input=','.join(map(str,c))+'\n')
    print(res)
    assert [list(map(int,x.split())) for x in res.splitlines()[1:]]==[[278,third]]
from contextlib import redirect_stdout
from io import StringIO
import runpy
with redirect_stdout(StringIO()):
    prev=runpy.run_path(str(Path(__file__).resolve().with_name('lean_triangle_check.py')))
m3=prev['m3'];logu=prev['logu'];price=prev['price'];show=prev['show']
t0=F('.265');a=prev['a'];b=prev['b']
K0=F('3.243310')
K1=F(10,3)-F(14699938849160+third+prev['R4'][0]+prev['R6'][72],10**15)
assert K1<K0
for c,K in ((F('.2785'),K0),(F('.2781'),K1)):
    stripnew=2*logu(c*(2-5*t0)/(t0*(2-5*c)))
    leftg=K*(m3(c)[1]-m3(a)[0])
    leftf=K*logu(a*(1-c)/(c*(1-a)))
    rescue=prev['strip']-(stripnew+leftg+leftf)
    print('switch',c,'cost',show(K),'strip upper',show(stripnew),'left G upper',show(leftg),'left F upper',show(leftf),'rescue',show(rescue))
    for q in ['.30443','.304436','.304470','.304472','.304475','.304477','.304478','.304479']:
        for extra in (0,1):
            if K==K1 and not extra:continue
            net=prev['T']-stripnew-leftg-leftf-F(3,20)-price(b,True,extra)-price(F(q),False,extra)
            print(q,extra,show(net))
            if c==F('.2785') and q=='.304472' and extra:
                assert net>F('.00000633')
            if c==F('.2781') and q=='.304477':
                assert net>F('.00001393')

