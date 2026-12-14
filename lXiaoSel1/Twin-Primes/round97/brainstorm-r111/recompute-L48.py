"""Independent R111 price for the given L48 b table (coefficients only)."""
import io,contextlib,runpy
from pathlib import Path
from collections import defaultdict
from recompute111 import Profile, masses, lnlow, Z, PREC, K, F, ceil, printq, sha256
ROOT=Path(__file__).resolve().parent.parent
W=10**6
N=1000
A,D=125,250
def btable():
    path=ROOT/'literature'/'pair-square97.py'
    assert sha256(path.read_bytes()).hexdigest()=='fea3cede1eeabd27e425b3c6aabda98e141f492d0924e73903c78477a5d5e9a3'
    with contextlib.redirect_stdout(io.StringIO()):
        t=runpy.run_path(str(path))['lookup']
    data={}
    for (i,j),lst in t.items():
        for k,n in lst:
            assert 1<=k<i<=j and j+k+2<=125 and i+j+k>=125
            assert i+j+k+3<=250-(k+1)
            assert (k,i,j) not in data and 0<n<W and k<=61
            data[k,i,j]=n
    print('b table',len(data),'hash',sha256(str(sorted(data.items())).encode()).hexdigest())
    return data

def price(G,t):
    # Directed log weights, independently recomputed.
    lo=[0]
    hi=[0]
    for i in range(1,D):
        v=lnlow(i+1,i)
        lo.append((v-1)*Z//PREC)
        hi.append(ceil((v+101)*Z,PREC))
    def tag(i):return (0,0,0,0,0,98,289,621,395,893)[i//25]
    def aval(k,arr):return sum(tag(i)*arr[i] for i in range(A,D-k))
    Alo=[aval(k,lo)//1000 for k in range(D)]
    Ahi=[ceil(aval(k,hi),1000) for k in range(D)]
    g=G.at(N)
    l,h=map(list,zip(*(g(i) for i in range(501))))
    # For each active pair find P_1 upper prices. Dense in r only.
    pairs=defaultdict(list)
    for k,i,j in t:pairs[i,j].append(k)
    costs={}
    gain=0
    for (i,j),indexes in pairs.items():
        a,b=i+1,j+1
        pmin=max(0,l[i]+l[j]-h[i+j])
        pmax=h[a]+h[b]-l[a+b]
        run=0
        for r in range(D-1,min(indexes)-1,-1):
            # dJ in a unit r bin is between -span and +span
            span=h[r+1]-l[r]-l[r+a+b+1]+h[r+a+b]
            assert span>=0
            jl=l[r+i]+l[r+j]-h[r]-h[r+i+j]-span
            jh=h[r+a]+h[r+b]-l[r]-l[r+a+b]+span
            red=max(abs(pmin-jh),abs(pmax-jl))
            def trap(c):
                return max(0,min(a,b,c-r,a+b+r+1-c))
            neg=max(0,517*(trap(A)-max(0,i+j-A))+(1728-tag(r))*trap(D))
            red=min(red,neg*(Z//10**6))
            # s=N-a-b, derivative of r(s-r) positive on [r,r+1].
            assert N-a-b>2*(r+1)
            run+=ceil(K.numerator*red*N,K.denominator*r*(N-a-b-r))
            if (r,i,j) in t:costs[r,i,j]=run
    deg=defaultdict(int)
    half=defaultdict(int)
    linear=diag=0
    for (k,i,j),n in t.items():
        lv=517*(Z//1000)-Ahi[k]+Alo[k+i+2]+Alo[k+j+2]-costs[k,i,j]
        # Do not discard any sign. Sum both orders, including i=j once.
        for a,b in ((i,j),(j,i)) if i!=j else ((i,i),):
            linear+=lv*n*(lo[a]*lo[b] if lv>=0 else hi[a]*hi[b])
            diag+=n*n*hi[a]*hi[b]
            deg[k,a]+=n*hi[b]
            half[k]+=n*hi[a]*hi[b]
    p=F(linear,N*W*Z**3)
    q=F(diag,2*N*W**2*Z**2)
    r=F(sum(v*v*hi[a] for (k,a),v in deg.items()),N*W**2*Z**3)
    s=F(sum(v*v for v in half.values()),4*N*W**2*Z**4)
    out=p-q-r-s
    print('pairs',len(pairs),'penalties',len(costs),'linear, diag, one, four')
    print(printq(p),printq(q,False),printq(r,False),printq(s,False))
    print('L48 sum >=',printq(out),'target?',out>=F(108083345946,10**14))
    return out
if __name__=='__main__':
    G=Profile(masses())
    price(G,btable())
