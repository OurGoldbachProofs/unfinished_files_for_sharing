"""LD68: tagged Gram, forced conditional witnesses and same-row shape refund."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from refund65 import curve, K, GRID, up, down, lg
from gram67 import plane, lgr
import sys
assert sha256(Path(__file__).with_name('gram67.py').read_bytes()).hexdigest().startswith('6b7e37d4')
N,S,ROUND=1000,10**8,10**17
A,B=F(1,8),F(1,4)
u,v=F('2.245'),F('1.728')
c=u*A+v*(B-A)
cap=F('.36067')
d=cap-c*c
aa=[0]*5+[98,289,621,395,893]+[0]*35
def phi(x):return u*min(x,A)+v*max(0,min(x,B)-A)
def theta(x,j):return phi(x)+aa[j]*max(0,B-x)/1000
def cost():
    I=u*u*A+v*v*(B-A);prefix=0
    for k in range(5,10):
        a=F(aa[k],1000);b=F(k,40);e=F(k+1,40)
        L=lg(e/b,True);L0=lg(e/b)
        I+=(2*(u-v)*a+a*a+2*prefix*a)*(B*L-e+b)
        I+=a*a*(B*L*L-2*e*L0+2*(e-b))
        prefix+=a*L
    return I
err=F(3,10**10)
def prices(y):
    assert 1-y[-1]<F(2,10**10)
    assert y[1250]>u/8 and y[2690]**2>cap and d>F(1,9)
    J2=u*u*(lg(1/(1-A))-A)
    Lc=F(0);L0=F(0);hit=0
    credits={}
    for i in range(1250,2690):
        x=F(i,GRID);X=F(i+1,GRID)
        j=i//250
        t=theta(x,j); mask=(x>=F(1,5))
        W=lg(F(i+1,i))+lg(F(GRID-i,GRID-i-1))
        J2+=min(y[i]**2,t*t+mask*d)*W
        if 2000<=i<2500:
            w=F(18,100)*(1-X)
            assert F(1,8)<w<F(3,20)
            q=t+theta(w,5)-c
            g=y[i]+y[down(GRID*w)]-y[up(GRID*(X+w))]-err
            p=t*t+d-(y[i+1]+err)**2
            assert p>0 and q>0 and g>0
            s=min(p,q*q+g*g)
            assert s<F(1,10)
            hit+=int(q*q<p)
            credits[i]=s
            Lc+=F(336,1000)*s*W
            L0+=F(336,1000)*min(p,q*q)*W
    assert all(a<1000 for a in aa)
    assert theta(F(1,5),8)>F('.42') and c<F('.5')
    assert (2*F('.42')-c)**2+d>F('.2')
    J2+=cap*lgr(F(731,269))
    return J2,Lc,L0,hit,credits
def cards(y):
    def long(k):
        t=F(k*GRID,2*N);j=down(t)
        return 0 if j>=4800 else 1-y[j]-(t-j)*(y[j+1]-y[j])
    def card(i,j,m):
        # For m=-1 long R, else tagged short h_m.
        def val(k):
            x=F(k,2*N)
            if m<0:return S*(long(k)+long(2*N-k))
            return S*(2*c-phi(x)-phi(1-x)-F(m,1000)*max(0,B-x))
        a=up(val(2*i))+int(m<0)
        b=up(val(2*i+2*j))+int(m<0)
        p=down(val(2*i+j))-int(m<0)
        e=a+b-2*p
        assert e>=0
        if j%2==0:return 6*(a-e),6*a,6*(b-a)//j
        return -6*a,-6*(a-e),-6*(b-a)//j
    def deck(m):
        return tuple([card(i,j,m) for i in range(N-j+1)] for j in range(1,4))
    U=(6*S,)+deck(-1)
    H=[deck(m) for m in aa[:11]]
    # Any sum of two marked coordinates is >=1/4; then use untagged h.
    return U,tuple([h[j] for h in H] for j in range(3))
def scan(y):
    assert N%40==0
    T,(V,W,U)=cards(y)
    z=6*int(S*c); ix=[i*40//N if i*4<N else 0 for i in range(N+1)]
    total=hits=cnt=0
    for i in range(1,N//4+1):
        I=ix[i]
        for j in range(i,(N-i)//3+1):
            J=ix[j]
            for k in range(j,(N-i-j-4)//2+1):
                r=N-i-j-k-3
                assert r>=k+1 and 4*r>=N
                cnt+=1
                K0=ix[k]
                # For a subset of positions use its largest coordinate's tag
                # if exactly one tag and the sum is <1/4. Otherwise immaterial.
                a,b,m=V[I][i]; d,e,f=V[J][j]; g,h,l=V[K0][k]
                o,p,s=W[J][i+j]; t,u0,v0=W[K0][i+k]; w,x,y0=W[K0][j+k]
                z0,z1,z2=U[K0][i+j+k]
                L=z+a+d+g+o+t+w+z0;H=z+b+e+h+p+u0+x+z1
                u1=m+s+v0+z2;u2=f+s+y0+z2;u3=l+v0+y0+z2
                if L+H+u1+u2+u3>=0:e,f,g,h=L,u1,u2,u3
                else:e,f,g,h=-H,-u1,-u2,-u3
                a,b,c0,d=plane(T,i,j,k)
                den=1
                if 5*i>=N:
                    e,f,g,h=4*e+6*S,4*f,4*g,4*h
                    a,b,c0,d=5*a,5*b,5*c0,5*d
                    den=5
                t=a-e; x=b-f; y0=c0-g; z3=d-h
                M=(8*e+4*(f+g+h)+min(t,0)+min(t+x,0)+min(t+y0,0)+min(t+z3,0)
                   +min(t+x+y0,0)+min(t+x+z3,0)+min(t+y0+z3,0)+min(t+x+y0+z3,0))
                if M<=0:continue
                hits+=1
                tie=6 if i==k else (2 if i==j or j==k else 1)
                total+=16*N*ROUND*M*M//((48*S*den)**2*tie*(2*i+1)*(2*j+1)*(2*k+1)*(2*r+3))
    return cnt,hits,total
def testrows(y,cr):
    # Toy exponents of individual true factors rounded down independently.
    from functools import lru_cache
    X=2**18; P=[0]*(2*X+3)
    for p in range(2,len(P)):
        if P[p]==0:
            for r in range(p,len(P),p):P[r]=p
    @lru_cache(None)
    def idx(p):return ((p**5000).bit_length()-1)//9
    def shape(n):
        out=[]
        while n>1:
            p=P[n];out.append(p);n//=p
        if len(out)!=len(set(out)):return []
        return [idx(p) for p in reversed(out)]
    @lru_cache(None)
    def g(i):return y[i] if i<4800 else F(1)
    @lru_cache(None)
    def h(i,j):return c-phi(F(i,GRID))-F(j,1000)*max(0,B-F(i,GRID))
    def original(t):
        return sum(s*h(i,j) for s,i,j in t)
    def direct(x):
        t=[(1,0,0)]
        for a in x:
            t += [(-s,i+a,j+aa[a//250]) for s,i,j in t]
        return original(t),sum(s*(1-g(i)) for s,i,j in t)
    for sign in [-2,2]:
        count=[0]*6
        for n in range(X+1,2*X+1):
            if P[n+sign]!=n+sign:continue
            x=shape(n)
            if not x or sum(x)<GRID:continue
            count[0]+=1
            count[1]+=int(len(x)==1)
            b,r=direct(x)
            z=0
            if len(x)==1:z=cap
            if len(x) in (2,4):z=min(r*r,b*b+d*(min(x)>=2000))
            for a,i in enumerate(x):
                if 2000<=i<2500 and len(x) in (2,3) and 100*min(x[:a]+x[a+1:])>=18*(GRID-i):
                    z+=cr[i];count[len(x)]+=1
            if len(x)==3 and sum(2000<=i<2500 for i in x)==2:count[4]+=1
            if len(x)==4 and min(x)>=2000:count[5]+=1
            assert z<=b*b+d*(min(x)>=2000)+r*r*(len(x)==3)
        print('toy',sign,count)

record=(6882111,5624992,3555508887880052)
def main():
    _,y=curve()
    J2,Lc,L0,hit,cr=prices(y)
    I=cost()
    if '--toy' in sys.argv or '--replay' in sys.argv:testrows(y,cr)
    print('phi and d:',c,d)
    print('I_upper, semi, forceQ, forceQR at 1e14, active:',up(I*10**14),down(J2*10**14),down(L0*10**14),down(Lc*10**14),hit,flush=True)
    data=scan(y) if '--replay' in sys.argv or record is None else record
    print('four-cell, positive, sum 1e17:',data)
    if record is not None:assert data==record
    G4=K*F(data[2],ROUND); G2=K*(J2-d)-I
    old=F('5.3721869580514487')
    print('2,4,total lower at 1e14:',down(G2*10**14),down(G4*10**14),down((G2+G4+Lc)*10**14))
    print('result upper at 1e14:',up((old-G2-G4-Lc)*10**14))
if __name__=='__main__':main()
