"""R91b. Exact modular verification of the six lift/diagonalization formulae.
Normalization factors sqrt(p), sqrt(m) are stripped from both sides.
Only modular equalities are tested, not the asymptotic power saving.
"""
from math import gcd,isqrt
from hashlib import sha256
assert __debug__
def factors(n):
    u=[]
    for j in range(2,isqrt(n)+1):
        if n%j==0:
            u.append(j)
            while n%j==0:n//=j
    if n>1:u.append(n)
    return u

def root(q,d):
    F=factors(d)
    for a in range(2,200):
        b=pow(a,(q-1)//d,q)
        if all(pow(b,d//r,q)!=1 for r in F):
            assert pow(b,d,q)==1
            return b
    raise ValueError

def field(M,p):
    for j in range(1,2000):
        q=1+j*(2*M*M)*p*2**80
        assert q<2**160
        if any(pow(z,(q-1)//2,q)==q-1 for z in range(3,42,2)):
            # Every prime factor is 1 mod 2^80, hence q is prime.
            return q,root(q,M),root(q,p)
    raise ValueError

def tables(A,B,z,D,t):
    C=A+B
    # L with its (x,y) coordinates, two other arguments and quadratics,
    # k. Here L is the argument of the prescribed vector.
    return (
     ((1,1), (0,1,-B*B*C*z), (A,C,B*z), A*B*B*z),
     ((-1,1), (0,1,-A*A*C*z), (-B,C,A*z), A*A*B*z),
     ((A,C), (1,1,A*C*D*t), (0,1,B*C*D*t), -A*A*B*B*C*z),
     ((1,A), (1,-B,-A*A*C*z), (0,1,A*A*B*C*C*z), A*C*C*z),
     ((1,-B), (1,A,-B*B*C*z), (0,1,A*B*B*C*C*z), B*C*C*z),
     ((0,1), (1,A,B*z), (1,-B,A*z), -C*z)
    )
def run(p,A,B):
    m=p-1
    assert factors(p)==[p]
    C=A+B
    d=A*B*C;D=1
    for r in factors(m):
        while d%r==0:
            D*=r;d//=r
    assert D<=2*gcd(A,m)*gcd(B,m)*gcd(C,m)
    M=D*m
    xi=root(p,m)
    q,w,zp=field(M,p)
    W=[pow(w,i,q) for i in range(M)]
    lin=[[W[i*j%M] for j in range(M)] for i in range(M)]
    out=sha256()
    def dft(x):return [sum(b*c for b,c in zip(x,v))%q for v in lin]
    def chirp(k,x):return [b*W[(k*i*i)%M]%q for i,b in enumerate(x)]
    def vector(r,s):return dft(chirp(r,[(s+i%m)**4+17*s*i%m for i in range(M)]))
    def leg(i,s):return (s+i%m)**4+17*s*i%m
    u=[pow(xi,j,p) for j in range(m)]
    reps=0
    gauss=0
    counts=[0]*6
    for c in (-2,2):
        F=[pow(zp,(c*a)%p,q) for a in u]
        g=[sum(a*b for a,b in zip(F,lin[(D*i)%M]))%q for i in range(m)]
        for t in (range(m) if p<100 else (1,)):
            z=t*pow(d,-1,m)%m
            l=0 if t==0 else (3*t+7)%m
            for idx,((h,j),(x1,y1,c1),(x2,y2,c2),k) in enumerate(tables(A,B,z,D,t)):
                for x,y in ((1,0),(0,1),(1,1)):
                    assert (D*t*(h*x+j*y)**2-k*x*x-c1*(x1*x+y1*y)**2-c2*(x2*x+y2*y)**2)%M==0
                K=g if idx<3 else F
                raw=sum(K[x]*W[D*((t*(h*x+j*y)**2+l*(h*x+j*y))%m)]
                        *leg(x1*x+y1*y,2)*leg(x2*x+y2*y,7)
                        for x in range(m) for y in range(m))%q
                U=vector(c1,2);V=vector(c2,7)
                H=dft(chirp(k,K*D))
                pairs=[(i,b) for i in range(M) for b in range(M)
                       if (i*y1+b*y2+D*l*j)%M==0]
                val=sum(U[-i]*V[-b]*H[(i*x1+b*x2+D*l*h)%M] for i,b in pairs)%q
                assert val==(D*D*M*raw)%q
                counts[idx]+=int(raw!=0)
                out.update(f'{raw}|{len(pairs)};'.encode())
                reps+=1
                if idx>=3:continue
                r=gcd(2*k,M);n=M//r
                if n==1:continue
                s=2*k//r;si=pow(s,-1,n)
                b0=-k*n
                Q=dft(chirp(k,[1]*M))
                Q0=Q[b0%M]
                assert Q0!=0
                for b in range(M):
                    y=b-b0
                    if y%r:assert Q[b]==0
                    else:
                        phase=-s*si**2*y**2-2*b0*si*y
                        assert phase%(2*r)==0
                        assert Q[b]==Q0*W[(phase//(2*r))%M]%q
                for l0 in (b0,(3*t+7)%M):
                    assert H[l0%M]==sum(F[x]*Q[(l0+D*x)%M] for x in range(m))%q
                    gauss+=1
    assert min(counts)>0
    print(p,A,B,D,reps,gauss,counts,out.hexdigest()[:16])
print("p A B D lift_checks Gauss_checks nonzero_by_leg digest")
for args in ((7,2,2),(13,1,2),(17,3,5),(19,1,1),(29,4,1),(257,1,1)):
    run(*args)
print('PASS')

