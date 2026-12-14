"""R97-L49. Directed cross and triple correction. py -3 -B clash97.py.
Standard library; loads the frozen L48 integer choices, no rerunning its toy array."""
from pathlib import Path
from hashlib import sha256
import runpy
from collections import defaultdict

src=Path(__file__).with_name("pair-square97.py")
assert sha256(src.read_bytes()).hexdigest().startswith('fea3cede')
z=runpy.run_path(str(src))
S,W,N,A,K=(z[k] for k in ('S','W','N','A','K'))
F,lm,um,ll,hh=(z[k] for k in ('F','lm','um','ll','hh'))
down,up,ceil=(z[k] for k in ('down','up','ceil'))
dl=defaultdict(int);du=defaultdict(int)
cl=defaultdict(int);cu=defaultdict(int)
b=defaultdict(int)
for (i,j),ts in z['lookup'].items():
    for k,h in ts:
        b[k,i,j]=b[k,j,i]=h*(S//W)
        f=1+(i!=j)
        for m,d,c in ((lm,dl,cl),(um,du,cu)):
            d[k,i]+=h*m[j]
            if i!=j:d[k,j]+=h*m[i]
            c[k]+=f*h*m[i]*m[j]
# C_k is c[k]/(2 W S^2), d_k is d[k,i]/(W S).
saving=F(sum((S//(i+1))*v*(cl[k+i]+cl[k+i+1]) for (k,i),v in dl.items()),2*S**4*W**2*N)
print('disjoint drop',down(saving*10**14))
def line(k):
    # Scalar floor L(t,x,y,z) in units 1/S, constant on each open cell.
    fee=sum(um[i]*max(du[k-i-1,i],du[k-i,i]) for i in range(1,k+1))
    c=517*(S//N)+ll[k+1]+cl[k]//(2*W*S)-ceil(fee,W*S)
    l={};a={}
    j0=max(21,k+1)
    for i in range(j0,A-k-j0-2):
        l[i]=-hh[k+i]+dl[k,i]//W-ceil(max(cu[k+i],cu[k+i+1]),2*W*S)
        for j in range(i,A-k-i-2):
            # The ordering i<=j holds; no off-grid bounds on A0 needed.
            a[i,j]=ll[k+i+j+3]-ceil(max(du[k+i,j],du[k+i+1,j])+max(du[k+j,i],du[k+j+1,i]),W)
    m=v=cnt=pos=0
    one=defaultdict(int);two=defaultdict(int)
    for i in range(j0,(A-k)//2):
        for j in range(i,(A-k)//2):
            for r in range(max(j,A-k-i-j),A-k-j-2):
                assert k<i and i+j+r+k>=A and j+r+k+3<=A and i>=21
                cnt+=1
                L=c+l[i]+l[j]+l[r]+a[i,j]+a[i,r]+a[j,r]-max(b[k+i,j,r],b[k+i+1,j,r])
                if L<=0:continue
                pos+=1
                f=1 if i==r else 3 if i==j or j==r else 6
                v+=f*lm[i]*lm[j]*lm[r]*L
                m+=f*um[i]*um[j]*um[r]
                for u,p,q in ((i,j,r),(j,i,r),(r,i,j)):
                    one[u]+=f*um[p]*um[q]
                    two[p,q]+=f*(1+(p==q))*um[u]
    # m/(6*S^3); one/(6*S^2); two/(6*S)
    norm=(m*6*S**3+
          sum(um[p]*um[q]*w*w//(1+(p==q)) for (p,q),w in two.items())*S**2+
          sum(um[u]*w*w for u,w in one.items())*S+m*m)
    linear=v*6*S**2
    amp=linear*W//norm if norm else 0
    assert 0<=amp<=W
    val=F(amp*(2*linear*W-norm*amp),36*S**6*W**2*N)
    return cnt,pos,amp,val
vals=list(map(line,range(42)))
gain=sum(v[-1] for v in vals)
print('tested, active, amplitude, triple 1e-14',sum(v[0] for v in vals),sum(v[1] for v in vals),max(v[2] for v in vals),down(gain*10**14))
for j in (saving,saving+gain):
    print('increment, from LD70, total up 1e-14',down(j*10**14),down((z['price']+j)*10**14),*[up((F(t,10**12)-z['price']-j)*10**14) for t in (4753045909558,4748594742231)])

