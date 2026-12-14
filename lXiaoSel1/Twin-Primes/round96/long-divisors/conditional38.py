"""LD38: transfer the true conditional negative part to a clipped M=240 grid.
Python 3.10+; --replay also redoes the projection with the original x64 kernel.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import factorial as fac
import os,sys,subprocess,tempfile
HERE=Path(__file__).resolve().parent
assert __debug__
assert sha256((HERE/'slice37.py').read_bytes()).hexdigest().startswith('11e098f6')
import slice37 as ss
tr=ss.tr
def replay():
    f=HERE/'Slice37.cs'
    assert sha256(f.read_bytes()).hexdigest().startswith('d27476bd')
    with tempfile.TemporaryDirectory() as tmp:
        code=Path(tmp)/'Slice38.cs'
        code.write_text(f.read_text('ascii').replace('if(z<=6)','if(z<=17)'),encoding='ascii')
        exe=Path(tmp)/'Slice38.exe'
        compiler=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        subprocess.check_call([str(compiler),'/nologo','/optimize+','/platform:x64','/out:'+str(exe),str(code)])
        inp=('\n'.join(ss.rows())+'\n').encode('ascii')
        for row in subprocess.check_output([str(exe),'240','6'],input=inp).splitlines():
            yield tuple(map(int,row.split()))
DATA=[tuple(map(int,s.split())) for s in """240 17 8334441 1051117901675367
240 16 11287251 1383657039771017
240 15 15021955 1790805807088871
240 14 19675605 2283349878873809
240 13 25395546 2872950016217699
240 12 32338259 3572201482397030
240 11 40667948 4394713451529852
240 10 50554883 5355221697335942
240 9 62173485 6469758322800228
240 8 75700169 7755928692447368
240 7 91310926 9233402124055510
240 6 109178667 10924867533920075""".splitlines()]
def tab():
    if '--replay' in sys.argv:
        assert list(replay())==DATA
    assert DATA[-1] in ss.expected
    h=tr.hs(7,F(0));L,R=tr.L,tr.R
    assert (L,R)==(140,36)
    assert F(100,2*3**36)<F(4,10**16)
    assert F(6*100*50*100*100*5,10**16)<F(1,10**6)
    def signed(k,V):
        assert k in (3,5,7)
        total=0
        for j in range(1,k):
            for m in range(2*j,V):
                l=k-j
                assert 2*V-1-m>=2*l+2
                b=h[l][2*V-1-m][:R+1];a=h[j][m]
                v=V-m
                a=[(a[i] if i<=L else 0)*v*v-2*v*(a[i-1] if 1<=i<=L+1 else 0)+(a[i-2] if i>=2 else 0) for i in range(L+3)]
                total+=(-1)**j*sum(x*sum(y*z for y,z in zip(tr.T[i],b)) for i,x in enumerate(a))
        return V*F(h[k][2*V][0],tr.Q)+F(total,2*tr.D*tr.Q**2*V)
    vs=[40]
    tails9=ss.t9(False)
    i9,t11=ss.tail11(vs)
    n9=(tails9[40]+t11[40]-i9[40]+F(2,10**6))/2
    print('N9 upper',float(n9))
    assert n9<F(10722186443,10**13)
    out={}
    K=F('3.24331')
    h7=F(1)
    q=10**12
    base=[134878270672,150169993982,164528024576,178085074814,190979842031,203349803885,212660581811,223928302780,235004876452,242391460325,249259897150,259275044579,265251613777,275015051621,280257227382,285180476674,289812295152,298969118636,303089075334,306983731783,310670752034,319651988010,322969900098,326123417030,329124305398,331983252350,334709984231]
    for v in range(40,13,-1):
        j=240//v
        a=F(DATA[17-j][-1],10**18)
        assert DATA[17-j][1]==j
        i5,i7=[signed(k,v) for k in (5,7)]
        h7=min(h7,a-i7+F(1,10**6))
        out[v]=K*(-i5+h7+n9+F(1,10**6))
        assert ss.c.up(out[v])<=base[v-14]
    for v in ss.sur.keys()-{40}:
        i3=signed(3,v)
        high=F({45:42363020398,50:46558293085,55:50655114057,60:53763676251,65:57011784339,70:60290647976,75:62237739836,80:65032318373,90:69049988182,100:72514905086}[v],q)
        out[v]=high+K*(i3-1+F(4,v)+F(2,10**6))
    print('V, K ordinary negative cap x10^12 (up)')
    for v in sorted(out):
        print(v,ss.c.up(out[v]))
if __name__=='__main__':tab()