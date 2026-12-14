"""LD44: strip credit on the existing B32 allowance, units as below."""
from fractions import Fraction as F
from pathlib import Path
import sys
from hashlib import sha256
import numpy as np
assert __debug__
N=42000;S=1000;Q=10**9
here=Path(__file__).resolve().parent
assert N//S==42
def ledger():
    data=(here/'strip44.txt').read_bytes()
    assert sha256(data).hexdigest().startswith('21daf2d3')
    if '--replay' in sys.argv:
        import prefix43
        assert prefix43.compile43('Strip44','07ad83ec')==data.decode().replace('\r','')
    a=np.array([list(map(int,s.split())) for s in data.splitlines()],dtype=np.int64)
    assert a.shape==(130,101) and np.array_equal(a[:,0],np.arange(13,143))
    print('calls',int(a[:,-1].sum()))
    assert np.all((a[:,2:-1]==0)|((a[:,2:-1]>=570)&(a[:,2:-1]<=622)))
    return a[:,2:-1]

def wlog(a,b):
    # 2 atanh(a/b) rounded up, as in B32.
    assert ((a>=0)&(2*a<=b)&(b<90000)).all()
    z=Q*a//b
    y=0
    for j in range(1,24,2):
        y=y+2*z//j
        z=z*a*a//(b*b)
    return y+100

def strip(i,data):
    # guaranteed on whole x-bin
    j=np.arange((5*(3*N//5-i)+20)//21,205*N//1000,dtype=np.int64)
    assert 4500<j[0] and j[-1]<=8610
    U=data[i//42-13,j//42-107]*(2*N//1000)-2*(42-i%42+42-j%42)
    H=np.where(4*(j+1)<=max(4*(N//5-i-1),3*N//5-i-1),6*N//5,
               np.where(4*j>=max(4*(N//5-i),3*N//5-i),2*N-3*(i+j),5*N//4))
    H=np.maximum(H,2*(i+3*j+4))
    mask=U>H
    U,H,j=U[mask],H[mask],j[mask]
    assert np.all((U-H)<=2*N//18) and np.all((j+1)*100<=21*(N-i-1))
    b=U+H-4*(i+j); c=4*j
    h=Q*b//(b-c)-wlog(b-2*c,b)
    assert np.all((h>0)&(h<=2*Q))
    slope=2*h*c*c//(b*b)
    gain=slope*(N-i-1)*(U-H)//(2*(j+1)**3)
    assert np.all(gain>=0)
    return min(int(gain.sum()),119*Q//1000)

def coeff(i,lam=F(72,100)):
    assert 0<=lam<=F(72,100)
    z=F(91,1000);u=F(21,100)
    x=F(i+1,N)
    rho=1-z-max(F(0),x-z*(1-x))**2/(2*x*(1-x))
    return rho-lam*(1-z*z)-max(F(0),2*u-4*lam*u*(1-u))

def credit(i,gain,lam=F(72,100)):
    return F(gain,Q)*coeff(i,lam)

def build():
    data=ledger()
    return {i:strip(i,data) for i in range(N//75,N//7)}

if __name__=='__main__':
    ls=build()
    assert all(F('.177')<coeff(i) for i in ls)
    print('max, nonzero',max(ls.values()),sum(v>0 for v in ls.values()))
    rows={75:[19126951344,19112519640,19070165563],60:[18605418707,18591333343,18549402648],
          55:[18371408432,18357604683,18316104457],50:[18085738456,18072360548,18031641549],
          45:[17741120926,17728361322,17688915574],40:[17307824506,17295971519,17258470994]}
    for V,row in rows.items():
        k=sum(credit(i,g) for i,g in ls.items() if i*V>=N)*4*10**10//N
        print(V,k,*(x-k for x in row))