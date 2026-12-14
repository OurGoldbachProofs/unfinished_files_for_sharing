"""R97r-E: rigorous directed constants for the genuine marked T1.
Use py -3 -B pressure97.py with asserts; no remote imports or Lean.
"""
from fractions import Fraction as Q
from math import factorial
from four97 import ln
from hashlib import sha256
assert __debug__
def ceil(n,d):return -(-n//d)
def upper(x):return ceil(x.numerator*10**12,x.denominator)
def lower(x):return -upper(-x)
def row(name,l,u):
    print(name,lower(l),upper(u))
N=10**6
M=10**4
R=10**20
P=10**16
hi=[R]*(M+1)
s=M*R
for i in range(M+1,16*M+1):
    hi.append(min(hi[-1],ceil(s,i)))
    s+=hi[-1]-hi[i-M]
assert hi[M+1]<R
def price(kind):
    # z=0.011 and b(v)=1-3 1_(.182,.206].  s is in units 1/(3aN)
    # with a=10 or 11.  alpha=1.1 has J upper end .011.
    a=10 if kind=='old' else 11
    left=(10 if kind=='old' else 11)*N//1000
    r=0 if kind=='none' else 11
    e=i0=0
    for j in range(left+1,475*N//1000+1):
        # min(.16,1-2v,(4-7v)/12,(10-19v)/20) *3000*N
        d=min(480*N,3000*N-6000*j,1000*N-1750*j,1500*N-2850*j)
        assert d+6000*j<=3000*N and 12*d+21000*j<=12000*N and 20*d+57000*j<=30000*N
        sn=d-3*N*r
        sd=3*N*a
        assert sn>3*sd and sn<=16*sd
        k=(sn-sd)*M//sd
        w=ceil(8000*P*(N-j+1)*sd*hi[k],a*N*N*sn*R)
        i0+=w if 182000<j<=206000 else 0
        e+=w
    return Q(e-i0,P),Q(i0,P)
bc,bi=price('old')
b0,b0i=price('none')
b1,b1i=price('one')
ec,e0,e1=bc+2*bi,b0+2*b0i,b1+2*b1i
assert ec<=Q('.0380448410606582')
print('errors *1e16',*[t*P for t in (ec,e0,e1,b0i,b1i)])
c=Q('.01'); z=Q('.011'); a=Q('.182'); b=Q('.206'); t=Q('.475')
K=Q('3.24331')
A,B=ln(Q(11,10))
h,k=ln(Q(2))
H=sum(Q(1,j) for j in range(1,4097))
ga=H-12*k-Q(1,8192)
gb=H-12*h-Q(1,8194)
def ex(g,m):
    return sum((-g)**j/factorial(j) for j in range(m+1))
u0,u1=ex(gb,13),ex(ga,14)
assert Q('.56145')<u0<u1<Q('.56147') and 0<A<B<Q('.1')
def W(x,y):return 4*(y-x)*(1-(x+y)/2)/z
I=W(a,b)
J=W(z,t)-3*I
C=W(c,z)
assert J>0
lo,up=J*u0,J*u1
row('C_b',lo,up)
row('C_nonI',(J+2*I)*u0,(J+2*I)*u1)
row('D_J',C*(u0-Q(2,factorial(14))), C*(u1+Q(2,factorial(14))))
D=C*(u1+Q(2,factorial(14)))
g0=Q('.008')-Q('.003040092009')-Q('.004608276361')-Q('1e-12')
g1=Q('.016')-g0
assert g0>Q('.00035163') and g1<Q('.01564837')
U=Q('.072514905086')
H3=4*K*(z-c)**2/(1-2*z)
H5=Q('.8')*K*(1-5*a)**4/(factorial(4)*factorial(5)*a**5)
print('triple-small, quint-high *1e12 (upper)',upper(H3),upper(H5))
ml=g0+lo-ec-e0
mu=g1+up+ec+e0
row('T marked',ml,mu)
ol=g0-H3-U-D+(1-B)*(lo-e1)
ou=(1-A)*(up+e1)+U
row('T one',ol,ou)
row('T many',ml-ou,mu-ol)
p1=(1-A)*((J+2*I)*u1+b1)+U
pp=(J+2*I)*u1+b0+bc+D+H3+U
pall=(J+4*I)*u1+e0+bc+D+H3+U+H5
row('T+ one',ol,p1)
row('T+ marked',ml,pp)
row('T+ all',ml,pall)
tau=Q('.43154772')
row('T-zero sufficient, necessary',tau-mu,tau-ml)
fbar=Q('.79392356427062')-Q('.008')-Q('.004608276361')+Q('.003040092009')
tnew=fbar-Q('.324331')-e0
row('zero re-centred budget',tnew,tnew)
# Sharp sign split of all positive three-prime cells.
def logq(q):
    assert q>0
    j=0
    while q>=2:q/=2;j+=1
    while q<1:q*=2;j-=1
    m,n=(0,0) if q==1 else ln(q)
    return m+min(j*h,j*k),n+max(j*h,j*k)
def zz(v,w,l,r):
    ans=0
    for i,sgn in ((1-v-l,1),(1-v-r,-1),(1-w-l,-1),(1-w-r,1)):
        ans+=i*sgn*logq(i)[int(sgn>0)]
    return ans
a0,a1=logq(b/a)
T00=8*(b-a)*logq(a/z)[1]-4*(a-z)*a0+12*zz(z,a,a,b)
T01=8*(b-a)*a1
C0=(1-A)/A
def block(v,w):
    return 4*C0*(w-v)*B-4*(z-c)*logq(w/v)[0]+4*(1+C0)*zz(c,z,v,w)
T11=block(z,a)+block(b,t)
T22=4*C0*(z-c)*B+4*(1+C0)*zz(c,z,c,z)
print('directed K times triple prices, 1e-12',
      *(upper(K*y) for y in (T00,T01,T00+T01,T11,T22,T11+T22,T00+T01+T11+T22)))
print('forced marked k>=4, 1e-12',lower(ml-K*(T11+T22)))
assert ml>Q('59.82002') and mu<Q('59.92609')
assert ol>Q('53.80800') and ou<Q('54.30892')
assert p1<Q('61.45490') and pp<Q('68.08381') and pall<Q('75.98292')
assert K*(T00+T01)<Q('1.77600') and K*(T11+T22)<Q('5.21220')
assert ml-K*(T11+T22)>Q('54.60782') and tnew>Q('.45268662')
assert tau-mu>Q('-59.49454') and tau-ml<Q('-59.38847')
# Surrogate integral sign tests on the limiting simplex with exact additive weights.
def triples():
    m=2000;Y=m//100;Z=11*m//1000;L=182*m//1000;R=206*m//1000;T=475*m//1000
    # Here j is the number of marked coordinates;
    # choose A=2/21 (close to log 1.1) and multiply all weights by 2*m^2.
    cells=[0]*3;pos=[0]*3;digest=sha256()
    def d(x):return 4*x*(m-x)
    def mul(x):return -2 if L<x<=R else 1
    for x in range(Y+1,m//3+1):
        for y in range(x+1,(m-x-1)//2+1):
            w=m-x-y
            if w<=y:continue
            j=int(x<=Z)+int(y<=Z)
            f=m*m-sum(max(m-2*v,0)**2 for v in (x,y,w))+max(m-2*(x+y),0)**2
            assert 0<=f<=d(x)
            score=(2 if x<=L else -4)*f
            for v in (x,y,w):
                if v<=T:score-=d(v)*mul(v)*(2-21*(j-int(v<=Z)))
            flag=(L<y<=R if j==0 else (y<=T and not L<y<=R) if j==1 else True)
            assert flag==(score>0)
            if flag:
                if j==0:
                    numerator=4*d(x+y) if x>L else 4*d(y)-8*x*(w-y)
                elif j==1:numerator=19*d(y)-8*x*(w-y)
                else:numerator=19*(d(x)+d(y))+16*x*y
                assert score==numerator
            cells[j]+=1;pos[j]+=int(flag)
            digest.update(str(score).encode()+b'\n')
    print('simplex cells and positive',cells,pos,digest.hexdigest())
triples()

