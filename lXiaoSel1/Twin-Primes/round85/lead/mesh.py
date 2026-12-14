"""R85 reprice the R76c envelope with no edits to any historical program.
Only certified integer profiles read in; no local session, no Lean.
"""
from pathlib import Path
from fractions import Fraction as F
import subprocess as sp,hashlib
assert __debug__
root=Path(__file__).resolve().parents[2]
cs=root/'round76/correlation/MarkedA.cs'
assert hashlib.sha256(cs.read_bytes()).hexdigest().upper()=='C233DFDBEB65CE14B042302A31459BB7B2F4123A1D222FB2B006E8B6C30E1C89'
def log(t,up=False):
    y=(t-1)/(t+1)
    assert 0<=y<F(2,3)
    return 2*sum(y**(2*j+1)/(2*j+1) for j in range(22))+(2*y**45/(45*(1-y*y)) if up else 0)
def prices(upper,K=128):
    def price(i):
        x=2+F(i,K)
        a=log(x/2)
        lower=2*a+4/x-2+F(2,3)*(a+6/x-6/x**2+F(8,3)/x**3-F(11,6))
        if upper:return max(0,int(1000*(1+lower-(1+1/x)*log(x-1,True))))
        s=x+2
        return max(0,int(10000*(s/(s-1)-log(s-1,True)+(s/(s-1)-(s-4)/6)*lower)))
    if upper:c=[price(i) for i in range(2*K+1)]+[0]
    else:c=[int(10000*(1+1/(1+F(i,K))-log(1+F(i,K),True))) for i in range(1,2*K+1)]+[price(i) for i in range(1,K+1)]+[0]
    for i in range(1,len(c)):c[i]=min(c[i-1],c[i])
    assert c[-1]==0 and min(c)>=0
    return ','.join(map(str,c))
grids=[('Third',20000,1817901684,52725872551465),('Fourth',5200,3219045007,17161467319450),('Fifth',1520,628366075,7068462952969)]
last=138763586,207
K85=F(10,3)-F(14699938849160+sum(z[3] for z in grids),10**15)-F(sum(last),10**13)
def run():
    for method,R,w,g in grids:
        cmd=f"Add-Type -Path ./MarkedA.cs -CompilerOptions '/optimize+'; [MarkedA]::{method}({R},[Console]::ReadLine())"
        line=sp.check_output(['pwsh','-NoProfile','-Command',cmd],input=prices(method=='Fourth')+'\n',text=True,cwd=cs.parent).strip()
        print(line,flush=True)
        assert line==f'{method} R={R} positive={w} numerator={g} denominator=1000000000000000'
def late(R,a,b):
    src=Path(__file__).with_name('Price85.cs')
    assert hashlib.sha256(src.read_bytes()).hexdigest().upper()=='9D44F7CA5AB65C8119E2E5CED1055B092F5E7F012B030A22339F881B160F0E29'
    cmd=f"Add-Type -Path ./Price85.cs -CompilerOptions '/optimize+'; [Price85]::Check({R},8,[Console]::ReadLine(),[Console]::ReadLine())"
    line=sp.check_output(['pwsh','-NoProfile','-Command',cmd],input=prices(True)+'\n'+prices(False)+'\n',text=True,cwd=src.parent).strip()
    print(line,flush=True)
    assert line==f'R {R} step 8 Q 10000000000000 totals 0,0,0,0,{a},{b},0,0,0,0,0,0,0,0'
if __name__=='__main__':
    import sys
    assert sys.argv[1:] in ([],['--replay'],['--late'])
    if '--replay' in sys.argv:run()
    late(900,98665548,83)
    if len(sys.argv)>1: late(3000,*last)
    print('certified upper price (using stored entries unless --replay)',K85, float(K85))
