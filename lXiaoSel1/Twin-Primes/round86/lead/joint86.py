"""R86b fixed u update, after R85b. Python 3 + NumPy. Numeric tables read as text, never executed."""
from fractions import Fraction as F
import ast,re
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"round84/lead"))
from threshold import K,T,u3,u4,D,layer,log,mf,ratio,gate,a,show
from fixed86 import PRICE
from band86 import logs,run_cs
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"round85/lead"))
from mesh import K85
assert K85<K
DELTA=F(1011851410971,10**15)
assert DELTA<F(1011851410971509,10**18)
K=K85-DELTA
assert __debug__ and a==F('.206')
root=Path(__file__).resolve().parents[2]
p74=(root/'round74/lead/price.py.txt').read_text(encoding='utf-8')
p72=(root/'round72/lead/bounds.py.txt').read_text(encoding='utf-8')
def table(s):return ast.literal_eval(re.search('^'+s+r'=(\[.*?\])$',p74,re.M)[1])
rows=table('rows');rows4=table('rows4')
assert len(rows)==30 and len(rows4)==13
O=re.search(r'^old=np.array\(\[0\]\*605\+(\[.*?\]),dtype=',p72,re.M)
old=np.array([0]*605+ast.literal_eval(O[1]),dtype=np.int64)
assert len(old)==626 and (old[:606]==0).all() and (old[:-1]<=old[1:]).all()
A0=F(10,3)-F(65011441946548,D)
base=int((A0-K)*D)
assert F(base,D)==A0-K
R=18000
bprice=0
for k,_,z in run_cs(20000):
    V=F(k+1,20000)
    d=(1-V)/2
    c=2*logs(V/(d-V))[1]/d
    e=F(z,10**10)-c
    bprice+=int(D*max(0,e)/(k+1))
dBal=F(bprice,D)*log(F(13,12))
print("bal rate x1e15, bal saving",bprice,float(dBal))
def idx(n):return n*R//1000
def strip(i,small):
    d=0
    for j in range(idx(200)+1,5*R//24+1):
        # level t/(5R): use slot 3 for .161-.170, slot 1 for .206-.225.
        if small:t=min(5*(R-i-1-2*j),2*R+3*i-2*j)
        else:
            if j>i:continue
            t=5*(5*R//8-i-1)
        z=t-10*j
        if z<=0:continue
        assert 10*j<t<15*j
        d+=20*R*D*z//(j*t*t) # first positive term of 2*atanh(z/t)
    return d
v=[strip(i,True) for i in range(idx(161),idx(170))]
dSmall=sum(F(x*R,D*(i+1)*(R-i)) for i,x in enumerate(v,idx(161)))
b=F('.46');a0=F('.161');a1=F('.170')
small=log(a1*(1-a0)/a0/(1-a1),True)
bal=log((1-b)/b,True)
U=K*(1+small+bal)-dSmall-dBal-F(66479366252,10**14)
mfl=log(ratio)/2-1
M=np.zeros(R,dtype=np.int64)
for i in range(idx(279),idx(309)):
    k=i*2000//R
    M[i]=max(0,14699938849160+rows[k//2-279]+rows4[k//5-111]-65011441946548-base)
v={i:strip(i,False) for i in range(idx(206),idx(225))}
for i in range(idx(206),R//3):
    v[i]=max(v.get(i,0),PRICE[i*1000//R-206])
dE=F(min(v[i] for i in range(idx(206),idx(210))),D)*(layer(a,4)[0]-layer(F('.21'),4)[1])+F(min(PRICE),D)*layer(F('.21'),4)[0]
assert dE>0
Dnear=Dfar=Dextra=0
for i in range(idx(206),R//3):
    j=np.arange(i+2,(R-i-3)//2+1,dtype=np.int64);k=R-i-j
    if not len(j): continue
    assert (j+1<=k-2).all() and (k>R//3).all()
    med=np.maximum(M[i],M[j])
    d=np.maximum(np.minimum(5*(R-j-1),2*R+3*j),np.minimum(5*(R-k),2*R+3*(k-2)))
    d=d*1000//(5*R)
    assert 0<=d.min()<=d.max()<=625
    alt=np.maximum(old[d]-base,0) if i>=idx(210) else 0
    w=np.maximum(med+v.get(i,0),alt)
    assert 0<=w.min()<=w.max()<10**14 and int(w.max())*R<2**62
    def cell(w):
        num=w*R//((i+1)*(j+1)*k)
        assert int(num.max())*len(j)<2**62
        return int(num.sum())
    if i<idx(265):
        Dnear+=cell(w);Dextra+=cell(w)-cell(np.maximum(med,alt))
    else:Dfar+=cell(w)
glo,ghi=layer(F('.265'),3)
capG=K*ghi-F(Dfar,D)
other=K*(u3-glo+u4)-F(Dnear,D)-dE
C=T-other
joint=C/2-mf
top=U/2-mfl
cut=joint-capG/2
loT=-1+glo/8-capG/8
hiT=-1+ghi/8
show('R86b price K',K,1)
print('grid discounts near, far, near increment, /10^15',Dnear,Dfar,Dextra)
for n,x,big in [('dSmall',dSmall,0),('dE',dE,0),('small cap',K*small-dSmall,1),
                ('bal cap',K*bal-dBal,1),('glo',glo,0),('ghi',ghi,1),('capG',capG,1),
                ('other',other,1),('C',C,0),('joint',joint,0),('top',top,1),
                ('cut',cut,0),('cut-gate',cut-gate,0),('loT',loT,0),('hiT',hiT,1),
                ('G forced if B->0 & R<=.80',2*(joint-F('.80')),0),
                ('RT then at most',hiT-(joint-F('.80'))/4,1),
                ('R-4RT+5.5B lower',joint+4-ghi/2,0),('R-4RT+5.5B upper',top+4-glo/2,1),
                ('parity pseudo R',2+mfl,0)]:show(n,x,big)



assert (Dnear,Dfar,Dextra)==(1893983329762,1163768472703,930177594731)
assert bprice==441442780539 and dBal>F('.00003533427543')
assert other<F('.90156732958') and capG<F('.31483064771')
assert joint>F('.87254150808') and top<F('2.19774984948')
assert cut>F('.71512618423') and F(2,3)*(cut-F('.71512'))>F('.00000412')
