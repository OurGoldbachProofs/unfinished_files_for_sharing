"""R97b. Directed integer grid for an actual negative band of R97a.
Run with assertions and NumPy. Fractions are used outside the inner offer mesh.
"""
from fractions import Fraction as F
import numpy as np
from hashlib import sha256
assert __debug__
Q=10**7
K=F(324331,100000)
R=8000
M=1500
step=2
assert R%1000==0 and M>=1000
# log((b+a)/(b-a)), 0<=a/b<=.5. Lower within 100/Q.
def loglo(a,b):
    assert np.all(0<=a) and np.all(2*a<=b)
    val=0
    t=a*Q//b
    for j in range(1,22,2):
        val+=2*t//j
        t=t*a//b
        t=t*a//b
    return val

def offer(y,Y,e): # rounded down level, in units 1/(2R)
    p=np.minimum(R+y,2*R-3*Y)
    return np.where((3*(p-2*Y)>2*R)&(p-2*Y>4*e),p,0)
u,v=np.meshgrid(np.arange(R//40,19*R//100,step,dtype=np.int64),
                np.arange(R//40,R//10,step,dtype=np.int64))
ok=u>v
u=u[ok];v=v[ok]
U=u+step;V=v+step
offbase=offer(u+v,U+V,0)

def gain(t):
    T=t+1
    y=np.maximum(np.where(offbase-2*(U+V)>4*T,offbase,0),offer(t+v,T+V,U))
    old=(R-t)//2+((R-t)%2)-u-v
    new=np.minimum(4*v,y//2-T-U-V)
    ok=(U<=t)&(old<4*v)&(new>2*V)
    d=np.maximum(old[ok],2*v[ok]); e=new[ok]
    V0=V[ok];v0=v[ok]
    g=(2*R*loglo(e-2*V0,e)//e)-(2*R*(loglo(d-2*v0,d)+100)//d+1)
    assert np.all(g<50*Q)
    paid=np.maximum(g,0)*step**2*10**5//(U[ok]*V0)
    return F(int(paid.sum()),10**12),int((paid>0).sum())

def upper34(t):
    # y_i=(A+i*delta)/B. Every summand for I3 is rounded up.
    A=3*M*t; delta=R-4*t; B=3*M*(R-t)
    s=F(t,R-t)
    # use Python integers for the outer product
    price=0
    for i in range(M):
        a=A+i*delta
        z=int(loglo(B-3*a,B-a))+100
        price+=z*delta*B*10**5//(a*(B-a))+1
    return F(price,10**12),(1-4*s)**3/(144*s**3*(1-3*s))

def run():
    receipt=sha256()
    paid=0; positive=0
    count=F(0);score=F(0)
    prices=[];nomin=[]
    for t in range(182*R//1000,189*R//1000):
        T=t+1
        g,j=gain(t)
        paid+=j
        # price per dt/(t(1-t)) for t a real exponent
        old=F(4*int(loglo(R-5*T,R-T)),Q)
        i3,i4=upper34(t)
        base=old-K*(i3+i4)
        extra=g*F(R-T,R)
        n=base+extra
        val=8*F(t,R)**2*n-F(2,5)*K*i4
        oldval=8*F(t,R)**2*max(0,base)-F(2,5)*K*i4
        assert val>0
        assert oldval<0
        floor=F(R,T*(R-T))
        positive+=1
        score+=floor*val;count+=floor*n
        prices.append(val);nomin.append(n)
        receipt.update(("%d %d %d %d %d\n"%(t,j,g*10**12,val*10**12,n*10**12)).encode())
    lo=lambda x:(10**14*x).__floor__()
    print("rows; upgrades; min count; min price in 1e-14",positive,paid,lo(min(nomin)),lo(min(prices)))
    print("counts; weighted; twice weighted in 1e-14",lo(count),lo(score),lo(2*score))
    print("digest",receipt.hexdigest())
if __name__=="__main__":
    run()

