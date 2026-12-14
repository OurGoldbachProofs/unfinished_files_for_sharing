"""R85c/e independent integer mesh + positive geometric simplex enclosure.
No NumPy or project modules. Only the pinned R72/R74 integer arrays and R77 floor
and R85 price receipts (DP independently checked by independent-late.py) are inputs. Run py -3 -B rerouted-joint.py from this directory.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import comb, factorial
import re
assert __debug__
root=Path(__file__).resolve().parents[2]
def read(p,sha):
    b=(root/p).read_bytes()
    assert sha256(b).hexdigest().upper()==sha
    return b.decode('utf8')
old=read('round72/lead/bounds.py.txt','D2410664837A1725B6C15674FF96745C0F6D5B1666CD004676936AD8163FC58E')
new=read('round74/lead/price.py.txt','EBE5459E78B67C39BC8F5B6F49742703BC3F467A2AB2FEBF4C10EBF44F7A7A4E')
def seq(s,key):
    data=next(line for line in s.splitlines() if line.startswith(key)).split(key)[1].split(']')[0]
    return list(map(int,data.split(',')))
prev=seq(old,'old=np.array([0]*605+[')
third=seq(new,'rows=[')
fourth=seq(new,'rows4=[')
assert (len(prev),len(third),len(fourth))==(21,30,13)
Q=10**15
R=18000
# absolute discount below 10/3 of ordinary test
Aold=14699938849160+52725872551465+17161467319450+7068462952969+100*(138763586+207)
def verify(discount,triple,maxW,cutfloor,test,minB,minBphase,minB57):
    A=Aold+discount
    K=F(10,3)-F(A,Q)
    print('price', K)
    def lower(i,slot):
        # slot3: rho*5R = min(5(R-i-1-2j),2R+3i-2j)
        # slot1: rho*5R = 5(5R/8-i-1), j<=i
        if slot==1 and i>=4050:return 0
        if slot==3:js=range(3601,3751)
        else:js=range(3601,min(i,3750)+1)
        r=0
        for j in js:
            if slot==1:t=5*(11250-i-1)
            else:t=min(5*(R-i-1-2*j),2*R+3*i-2*j)
            if t<=10*j: continue
            assert t<15*j
            r+=20*R*Q*(t-10*j)//(j*t*t)
        return r
    smallDisc=sum(F(R*lower(i,3),Q*(i+1)*(R-i)) for i in range(2898,3060))
    low=[lower(i,1) for i in range(3708,6000)]
    min4=F(min(low[:72]),Q)
    def medium(i):
        if not 5022<=i<5562:return 0
        return max(0,14699938849160+third[i//18-279]+fourth[i//45-111]-A)
    med=[medium(i) for i in range(R)]
    def choose(l,r):
        d=min((R-r)//18,(2*R+3*l)//90)
        assert d<=625
        return 0 if d<606 else max(0,prev[d-605]+65011441946548-A)
    # Alternate covers by individual upper levels; on the x<=.21 slice neither applies.
    yy=[choose(i,i+1) for i in range(R)]
    zz=[choose(i-2,i) for i in range(R)]
    near=far=delta=cells=0
    for i in range(3708,6000):
        j=i+2
        while j+3<=R-i-j:
            z=R-i-j
            den=(i+1)*(j+1)*z
            m=max(med[i],med[j])
            alt=max(yy[j],zz[z]) if i>=3780 else 0
            fee=R*max(m+low[i-3708],alt)//den
            if i>=4770:far+=fee
            else:
                near+=fee
                delta+=fee-R*max(m,alt)//den
            j+=1;cells+=1
    assert (near,far,delta)==triple
    print('triangles',cells,'near, far, new part of near',near,far,delta)
    # Expanding in 1-w, not 1-2w: positive geometric tail gives a lower truncation.
    def mass(a,k,N=108):
        A,B=a.numerator,a.denominator
        b=B-k*A;c=A+b
        assert 0<b<c
        den=c**(N+1)
        coeff=[0]*(N+1)
        for j in range(N+1):
            val=A*b**j*c**(N-j)
            for i in range(j+1):coeff[i]+=(-1)**i*val*comb(j,i)
        coeff=[x*factorial(i) for i,x in enumerate(coeff)]
        out=[1]
        for j in range(k):
            new=[0]*(len(out)+N)
            for i,x in enumerate(out):
                for v,y in enumerate(coeff):new[i+v]+=x*y
            out=new
        num=F(B,A)*F(b,A)**(k-1)/factorial(k)*sum(F(x,factorial(i+k-1)) for i,x in enumerate(out))
        assert num>0
        return num/den**k,num/(den-b**(N+1))**k
    def logs(y):
        z=(y-1)/(y+1)
        assert 0<z<1
        t=2*sum(z**j/j for j in range(1,240,2))
        return t,t+2*z**241/(241*(1-z*z))
    a=F('0.206')
    glo,ghi=mass(F('0.265'),3)
    _,u3=mass(a,3)
    l4,u4=mass(a,4)
    _,u421=mass(F('0.21'),4)
    fee4=min4*(l4-u421)
    assert fee4>F('.00001628421') and smallDisc>F('.00056042430')
    s=logs(F(170*839,830*161))[1]
    v=logs(F(54,46))[1]
    mlo,mhi=[x/2-1 for x in logs(F(839*54*17*397,161*46*83*103))]
    J=F(62838563147526+62769948281070+14855845409363+921099929154,Q)+F(12096880298734,3*Q)+F(15409688529763,15*Q)
    floor=F(7,2)*logs(F(3))[0]-4*logs(6*a/(1-a))[1]+J
    S=K*s-smallDisc;V=K*v
    D=K*(u3-glo+u4)-F(near,Q)-fee4
    Z=K*ghi-F(far,Q)
    lo=(floor-D)/2-mhi;hi=(K+S+V)/2-mlo
    cut=lo-Z/2
    B=F(2,3)*(cut-test)
    Bphase=F(2,3)*(cut+mlo-F('.50175'))
    assert hi<maxW and cut>cutfloor
    assert B>minB and Bphase>minBphase
    assert cut+mlo>cutfloor-F('.212635489863')
    assert F(2,3)*(cut-F('.71457'))>minB57
    def show(l,x,upper=False):
        f=-1 if upper else 1
        y=f*((x*f*10**14)//1)
        print(l,'<=' if upper else '>=',str(y//10**14)+'.'+str(y%10**14).zfill(14))
    for name,x,up in [('S',S,1),('V',V,1),('D',D,1),('Z',Z,1),('Wlow',lo,0),('Whigh',hi,1),
                      ('raw lower',cut+mlo,0),('B conditional on disk test',Bphase,0),('cut',cut,0),('B under condition',B,0)]:
        show(name,x,up)
    

verify(785483832409,(1348230955662,883853275542,364877693366),
       F('2.19823862264'),F('.71466237552'),F('.71466'),
       F('.00000158'),F('.00018458'),F('.00006158'))
verify(1011851410971,(1328811449229,867571552244,365005714198),
       F('2.19809991345'),F('.71468711706'),F('.71468'),
       F('.00000474'),F('.00020108'),F('.00007807'))
print("PASS: independent arithmetic for R85c and R85e")
