"""R95c. Integer interval arithmetic for marginal/primewise debits.
The incidence caps are analytic inputs, never inferred from the stress functions.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import sys
assert __debug__
root=Path(__file__).resolve().parents[2]
for p,h in [('round84/lead/threshold.py','1b01f89ebd'),
            ('round90/long-divisors/slice_check.py','6b978e146f')]:
    assert sha256((root/p).read_bytes()).hexdigest().startswith(h)
sys.path.insert(0,str(root/'round90/long-divisors'))
from slice_check import mass, m3, log
from threshold import layer,show
D=10**20
R=100000
b,m,u=map(F,['.206','.228','.25'])
K=F('3.243310')
Km=F('3.14')
T=F('3.85059995')
Mid=F('.372103761')
assert 8*b*b>4*u*u and 2*m>u and 8*(u-m)**2<4*b*b
def floor(x):
    return x.numerator*D//x.denominator
def ceil(x):return -floor(-x)
def lgb(n,d):
    # c=(n-d)/(n+d) <=1/2. Lower and upper scaled powers.
    assert d<=n<=3*d
    a=n-d; r=n+d
    lo=D*a//r; hi=-(-D*a//r)
    v=w=0
    for j in range(1,66,2):
        v+=2*lo//j
        w+=-(-2*hi//j)
        lo=lo*a*a//(r*r)
        hi=-(-hi*a*a//(r*r))
    w+=1 # 2D*(1/2)^67/(67*(1-1/4)) <1
    return v,w

def model(s):
    # ordinary raw E_s = all cofactor rows minus the high cofactor-pair row
    # double-even stress: twice all odd-order cofactor rows; no high triples
    a=F(1,2*s)
    ordinary=1+(2*log(3) if s==5 else log(2*s-1))
    odd=F(1)
    for j in range(3,2*s):
        l=layer(a,j)[0]
        ordinary+=l
        if j%2:odd+=l
    if s==3:cost=F(4)
    else:
        assert s==5
        h=tot=F(0)
        for j in range(1,81):
            if j%2:h+=F(1,j)
            tot+=h/((j+1)*2**j)
        cost=4*(1+tot+F(1,2**80))
    return ordinary,2*odd,cost

def check():
    e3,z3,c3=model(3)
    e5,z5,c5=model(5)
    for label,v,t in [('s=3 ordinary all',e3,0),('s=3 double-even all',z3,0),
                      ('s=5 ordinary all',e5,0),('s=5 double-even all',z5,0),
                      ('s=5 cap',c5,1)]:
        show(label,v,t)
    B=int(b*R); M=int(m*R); U=int(u*R)
    assert (F(B,R),F(M,R),F(U,R))==(b,m,u)
    extra=low=total=semi=semi2=ord3=ord5=par3=par5=0
    fees=[]
    for i in range(B,U):
        def w(j):return 4*j*j-8*(j-M)**2
        # D*w*dXi on [i/R,(i+1)/R] bounded between vl,vu.
        vl= D*w(i)//((i+1)*(R-i-1)*R)
        vu=-(-D*w(i+1)//(i*(R-i)*R))
        lam0=lgb(R-i-1-B,B)[0]
        lam1=lgb(R-i-B,B)[1]
        far0=lgb(2*R-3*i-3,R)[0]
        far1=lgb(2*R-3*i,R)[1]
        dl=floor((K*lam0+(F(10,3)-K)*far0)/D)
        du=ceil((K*lam1+(F(10,3)-K)*far1)/D)
        assert 3*D<dl<=du<4*D
        extra+=vu*ceil((F(10,3)-K)*far1/D)
        low+=vu*ceil(((K-Km)*lam1+(F(10,3)-K)*far1)/D)
        total+=vl
        semi+=vl*(dl-3*D)
        semi2+=vl*(dl-2*D)
        ord3+=vl*max(0,dl+floor(e3-c3)-lam1)
        ord5+=vl*max(0,dl+floor(e5-c5)-lam1)
        par3+=vl*max(0,dl+floor(z3-c3))
        par5+=vl*max(0,dl+floor(z5-c5))
        if (i+1-B)%100==0:
            fees.append(-(-low*10**14//(D*D)))
            low=0
    assert len(fees)==44 and not low
    fee=F(sum(fees),10**14)
    show('int w dXi',F(total,D))
    print('fees (1e-14) count / first / last / sum',len(fees),fees[0],fees[-1],sum(fees))
    if '--fees' in sys.argv:print(*fees)
    for name,n,t in [('far excess',extra,1),('semi only',semi,0),('semi only double',semi2,0),
                     ('ordinary E3',ord3,0),('ordinary E5',ord5,0),
                     ('double even E3',par3,0),('double even E5',par5,0)]:
        show(name,F(n,D**2),t)
    show('sum fixed fees',fee,True)
    raw=K*mass(b)[1]+F(extra,D**2)
    cut=T-Mid-raw
    credit=F(30,49)*(K*m3(F(2,7))[0]-F(3,20))
    show('high charge',raw,True)
    show('source credit',credit)
    show('both threshold',cut)
    show('minus threshold',cut+credit)
    assert cut>F('2.80557878') and cut+credit>F('2.80629611')
    assert raw<F('.672917404') and credit>F('.0007173255')
    assert fee==F(665720250905,10**14)
    assert F(ord5,D**2)>F('.11779359') and F(par5,D**2)>F('.16996443')
    assert F(semi,D**2)>F('.01532819') and F(semi2,D**2)>F('.06704205')
    for mu,base in [(0,F('2.80920440')),(1,F('2.80948143'))]:
        loss=base-cut-mu*credit
        assert loss<F(['.00362562','.00318532'][mu])
        show('net fee %d'%mu,loss,True)
        show('semiprime gain %d'%mu,F(semi,D**2)-loss)
        show('ordinary correction %d'%mu,F(ord5,D**2)-loss)
        show('double-even correction %d'%mu,F(par5,D**2)-loss)
        show('double-even miss after s=5 fixed correction %d'%mu,F('3.808')-F(par5,D**2)-cut-mu*credit,True)
if __name__=='__main__':check()

