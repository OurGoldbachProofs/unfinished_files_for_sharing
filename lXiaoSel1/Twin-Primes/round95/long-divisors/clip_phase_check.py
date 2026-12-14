"""R95 LD34. Clipped Dirichlet moment and fifth-degree reciprocal bound; exact integers."""
import contextlib,io
from fractions import Fraction as F
from math import factorial as fac,comb
from pathlib import Path
from hashlib import sha256
here=Path(__file__).resolve().parent
for name,digest in [('phase_check','c5c5d05d'),('truncate_check','63c07366')]:
    assert sha256((here/(name+'.py')).read_bytes()).hexdigest().startswith(digest)
assert __debug__
import phase_check as ph
import truncate_check as tr
Q=10**76
L,R=200,40
C=10**15
Vs=tr.VLS
assert min(Vs)>=60 and max(Vs)<=150
def tail(n,m):
    assert F(n+5,n+2)/m<=F(2,3)
    return 1+3*C*comb(n+4,3)*Q//m**(n+1)
end1,end2=tail(L,2),tail(R,60)
# Each row: the sequences h, Re H, Im H, H2.
def solve(k,t):
    assert 7<=k<=13 and 0<t<2
    D=k*t.denominator
    c=int(t*D); top=2*max(Vs)
    old=None
    for j in range(1,k+1):
        a=(4*j-k)*t.denominator
        this=[None]*(top+1);err=[None]*(top+1)
        for m in range(2*j,top+1):
            if m==2*j:
                q=Q if j==1 else 0
                h,r,s,d=[q],[q],[0],[q]
                f=[0]
            else:
                h,r,s,d=([sum(x)] for x in this[m-1])
                f=[sum(err[m-1])+end1]
            if j>1:
                A,X,Y,B=old[m-2]; E=prev_err[m-2]
            for i in range(L):
                l=a-i*D; den=m*(i+1)*D
                aa=xx=yy=bb=ee=0
                if j>1:
                    aa=A[i]*D;xx=X[i]*D;yy=Y[i]*D;bb=B[i]*D;ee=E[i]*D
                h.append((l*h[i]+aa)//den)
                r.append((l*r[i]-c*s[i]+aa+xx)//den)
                s.append((l*s[i]+c*r[i]+yy)//den)
                d.append((l*d[i]+aa+2*xx+bb)//den)
                f.append(((abs(l)+c)*f[i]+4*ee)//den+1)
            assert sum(f)+end1+end2 < 10**48
            this[m]=(h,r,s,d);err[m]=f
        if j==1:rev=this
        if j==k-1: last=this
        old,prev_err=this,err
    return old,last,rev

B=fac(L+R+1)
W=[[fac(i)*fac(j)*(B//fac(i+j+1)) for j in range(R+1)] for i in range(L+1)]
def pair(u,v):
    # Product integral in z and 1-z, 0<=z<=1.
    return sum(x*sum(y*c for y,c in zip(v,W[i])) for i,x in enumerate(u))

def priced(k,v,H):
    new,body,atom=H
    y0=new[2*v][0][0];y1=new[2*v][3][0]
    p0=p1=0
    for m in range(2*k-2,v):
        h,r,s,d=body[m]; hr,rr,sr,dr=atom[2*v-1-m]
        assert 2*v-1-m>=60
        z=pair(h,hr); p0+=z
        p1+=z+pair(d,hr)+2*(pair(r,rr)+pair(s,sr))
    fac0=6*fac(k)*tr.invgamma(k)/v**3
    def norm(y,p,l):
        vmin=F(y,Q)-F(p,2*Q*Q*B)
        assert vmin>0
        return fac0*(vmin+F(1,10**9))/l
    return norm(y0,p0,1),norm(y1,p1,k*k)
# Reciprocal via nonnegative defect z(1-z)(z^2-e*z+f)^2.
def recip(b,e,f):
    assert b>0
    s=[f,-e,1]
    a=[F(0)]*7
    for i,x in enumerate(s):
        for j,y in enumerate(s):
            a[i+j+1]+=x*y
            a[i+j+2]-=x*y
    c=sum(x*(-1/b)**i for i,x in enumerate(a))
    assert c<0
    out=[]
    for i,x in enumerate(a):
        out.append((i==0)-x/c-(b*out[-1] if i else 0))
    assert out[-1]==0
    return out[:-1]
def spectral(k,t,b,e,f):
    a=F(4,k); v=t/a
    _,_,q=ph.moments(k,v,d=5,n=1400)
    r=recip(b,e,f)
    qpay=sum((y.scale(x.numerator,x.denominator) for x,y in zip(r,q)),ph.C()).upper()
    assert 0<qpay<q[0].upper()
    J=F(2**(2*k+2),6*fac(k)**2)/ph.P**2*(ph.Q/(4*a*ph.sin_lower(a/2)))**k
    return J*qpay
def run():
    with contextlib.redirect_stdout(io.StringIO()):
        totals,sig=tr.higher(Vs)
    for k,nums in [(7,('1.68','4.5','.824','.131')),(9,('1.78','4.9','.709','.093')),(11,('1.78','4.5','.621','.071'))]:
        t,b,e,f=map(F,nums)
        H=solve(k,t)
        Qcost=spectral(k,t,b,e,f)
        # Replace the exact previous factors; the two h recurrences round differently.
        h=tr.hs(k,F(4,k))
        r0,s0=tr.en.bound(k)
        g=tr.invgamma(k)
        for v in Vs:
            prev=F(h[k][2*v][0],tr.Q)-tr.mix(h,k-1,1,v,False)
            mass=6*fac(k)*g*(prev+F(1,10**9))/v**3
            original=s0*tr.en.sqrt_up(min(mass/r0,1))
            p,z=priced(k,v,H)
            now=ph.sqrt_up((p+b*z)*Qcost)
            print(k,v,*[round(float(r),13) for r in (p,z/p,original,now)],flush=True)
            totals[v]+=min(now-original,0)
    for v in Vs:
        delta=v*tr.D0
        high=F('3.24331')*(totals[v]+sig[v])/2
        cost=F('21.1')/v**2+F('2.288')*tr.co.J(delta)/v+F(28,fac(int(F(v,2)+delta-7)))
        floor=4-F(8,v)-cost-high
        both=floor-F('1.303399003')
        minus=both+F('.0007173255')
        model=F('2.5420601')-(4+8*tr.co.loglo(2-F(4,v)))/v
        if v==75:
            assert totals[v]<F('.036489929') and high<F('.076621007')
            assert floor>F('3.80391223') and both>F('2.50051322')
            assert minus>F('2.50123055') and minus-model>F('.08355642')
        if v==80:assert high<F('.07900480') and floor>F('3.81088140')
        if v==100:assert high<F('.08730346') and floor>F('3.82842887')
        print('final',v,*[round(float(x),13) for x in (totals[v],high,floor,both,minus,minus-model)],flush=True)
if __name__=='__main__':run()
