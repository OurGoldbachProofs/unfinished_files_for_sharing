"""R97m. Rational constants and finite identities only, not an asymptotic test.

The last check uses genuine n+h primes, dyadic X=2^16. For that identity only
replace each log_X p by floor(1024 log_X p)/1024 and extend additively. This
is exact integer arithmetic for a finite algebra fixture, NOT a proof of a
sign, of support at an endpoint, or of the exponent 3/2.
"""
from fractions import Fraction as F
from math import gcd, lcm, prod
from itertools import product, combinations
from hashlib import sha256

def fmt(v):
    k = 10**12
    return (v*k).__floor__() / k

def constants():
    b, end = F(265,1000), F(303,1000)
    delta = end-b
    K = F(324331,100000)
    ms = [F(6001,10000),F(6094,10000)]
    assert F('.91644309296')-F('.316254')>ms[0]
    assert F('.92571983546658')-F('.316254')>ms[1]
    for r,low in [(350,7716285),(375,50445999),(400,87834499)]:
        target = 2*K-(K-1)*1000/r
        assert target>F(low,10**8)
        print('centered',r,fmt(target))
    for ra,rc,y0,y1,q in [
           (467,590,-601,3538,-416),(468,590,5909,10044,4091),
           (470,588,18786,22890,13033),(480,577,81645,85596,57303),
           (490,566,142102,145903,100874),(499,556,194572,198241,139527),
           (500,555,200292,203948,143777),(500,530,192454,195869,140761)]:
        a,c=F(ra,1000),F(rc,1000)
        slope=(1-c)/(a-b)
        z=c+slope*delta
        I=c*c/b+(1-c)**2/(a-b)
        assert I>=2 and z<1
        loss1=K*(z*z*delta-(z**3-c**3)/(3*slope))/(b*(1-b))
        loss2=K*(c*slope*delta**2+2*slope*slope*delta**3/3)/(b*(1-b))
        assert loss1==loss2
        s,t=(m*z*z-loss1-K*(I/2-1) for m in ms)
        v=s/(1+z*z)
        assert min(10**6*s-y0,10**6*t-y1,10**6*v-q)>0
        print('two slopes',ra,rc,fmt(s),fmt(t),fmt(v))

def gram():
    # Gram local identity on every squarefree divisor, prime 3 included.
    P=(3,5,7,11,13,17)
    phi={}; kern={}; ds={}
    for S in product((0,1),repeat=len(P)):
        A=[p for (p,bit) in zip(P,S) if bit]
        n=prod(A)
        phi[n]=prod(p-1 for p in A)
        kern[n]=prod(p-2 for p in A)
        ds[n]=[prod(t) for k in range(len(A)+1) for t in combinations(A,k)]
    for d,e in product(phi,repeat=2):
        assert phi[d]*phi[e]==phi[lcm(d,e)]*sum(kern[r] for r in ds[gcd(d,e)])
    print('Gram',len(phi)**2)

def marked():
    tests=0
    for n in range(1,7):
        for y in product((1,2,4,7),repeat=n):
            # Repeated coordinates are different labels.
            A=sum(y)+1
            g=[0]*(A+1)
            g[0]=1
            for r in y:
                for t in range(A,r-1,-1): g[t]-=g[t-r]
            assert sum(g)==0
            pref=[sum(g[:j+1]) for j in range(A)]
            N=sum(i*i for i in pref)
            # On v in (j,j+1) the derivative of the difference of
            # (1-v/A)_+ is -1/A times the following sum.
            assert sum(sum(g[:A-j])**2 for j in range(A))==N
            assert N>0
            # Reflection: test with an arbitrary integral linear primitive.
            D=sum(y)
            def op(h): return sum(g[i]*sum(h[i:]) for i in range(D+1))
            h=[(j*j-3*j+2)%17 for j in range(D)]
            assert op(h[::-1])==(-1)**(n+1)*op(h)
            tests+=1
    print('marked shapes',tests)

def arithmetic():
    X=1<<16
    Y=2*X+2
    lpf=[0]*(Y+1)
    for p in range(2,Y+1):
        if not lpf[p]:
            for j in range(p,Y+1,p):
                if not lpf[j]: lpf[j]=p
    lam=[0,1]+[0]*(Y-1)
    for j in range(2,Y+1): lam[j]=-lam[j//lpf[j]]
    b=F(265,1000)
    a,c=F(480,1000),F(577,1000)
    def ramp(i):
        t=F(i,1024)
        return c*max(0,1-t/b)+(1-c)*max(0,min(1,(a-t)/(a-b)))
    table=[ramp(i) for i in range(1100)]
    den=lcm(*(e.denominator for e in table))
    w=[int(v*den) for v in table]
    digest=sha256()
    for shift in (-2,2):
        total=rep=pairs=corep=0
        UU=VV=ZZ=BB=0
        for n in range(X+1,2*X+1):
            if lpf[n+shift]!=n+shift:continue
            total+=1
            t=n
            labels=[]
            while t>1:
                p=lpf[t]
                labels.append((p,(p**64).bit_length()-1))
                while t%p==0:t//=p
            rep+=prod(p for p,x in labels)!=n
            d={1:(0,1)}
            for p,x in labels:
                d.update({m*p:(k+x,-sign) for m,(k,sign) in d.items()})
            R=sum(sign*w[k] for k,sign in d.values())
            U=V=0
            for G in d:
                for l in d:
                    if G*l not in d or not w[d[G*l][0]]:continue
                    for r in d:
                        if G*l*r not in d or not w[d[G*r][0]]:continue
                        m=n//(G*l*r)
                        weight=w[d[G*l][0]]*w[d[G*r][0]]
                        U+=d[G][1]*lam[m]*weight
                        V+=d[l][1]*d[r][1]*weight
                        pairs+=1
                        corep+=gcd(G*l*r,m)>1
            assert (U,V)==(lam[n]*R**2,R**2)
            assert n!=lpf[n] or R==den
            UU+=U;VV+=V
            if lpf[n]==n:BB+=den**2
            elif lam[n]==-1:ZZ+=R*R
            digest.update(f'{shift} {n} {R} {U}\n'.encode())
        assert UU+2*BB+2*ZZ==VV
        print('shift,rows,repeats,terms,shared',shift,total,rep,pairs,corep)
        print('unscaled U V B Z',UU,VV,BB,ZZ,'denominator',den**2)
    print('integer test sha256',digest.hexdigest())

if __name__=='__main__':
    constants();gram();marked();arithmetic()
