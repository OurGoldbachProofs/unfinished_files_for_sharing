"""R111 independent J and dual waterline certificate. Does not run z.7 grids."""
from recompute111 import Profile,masses,lnlow,Z,PREC,F,ceil,printq
N=10000;A=2060;B=2499
a=F(A,N); b=F(B,N); k=F('.00321')
S=10**24
def logband(x,y):
    r=lnlow(x,y)
    return F(r-1,PREC),F(r+101,PREC)
def jmesh(G):
    g=G.at(N)
    L,H=map(list,zip(*(g(i) for i in range(5001))))
    peak=0
    jlo=jhi=0
    nlo=nhi=0
    for i in range(A,B):
        tl=th=0
        ml,mh=logband(i+1,i)
        for y in range(i,2*B-i):
            # W monotone in x and y; y*(1-x-y) rises in y and falls in x.
            assert N-(i+1)-2*(y+1)>0
            t=N-i-y-1
            w=2*(H[i+1]**2+max(0,H[i+1]+H[y+1]-L[i+y+2])**2)
            th+=ceil(S*N*w,Z**2*y*t)
            nhi+=1
            if i<y and i+y+2<=2*B:
                w=2*(L[i]**2+max(0,L[i]+L[y]-H[i+y])**2)
                tl+=S*N*w//(Z**2*(y+1)*t)
                nlo+=1
        assert 0<=tl<=th
        peak=max(peak,th)
        jlo+=tl*tl*ml.numerator//(S*ml.denominator)
        jhi+=ceil(th*th*mh.numerator,S*mh.denominator)
    print('cell counts',B-A,nlo,nhi,'peak up',peak,'J brackets',jlo,jhi,'unit 10^-24')
    assert (B-A,nlo,nhi)==(439,192282,193160)
    assert F(peak,S)<F('.286')
    assert F('.00702908')<F(jlo,S)<=F(jhi,S)<F('.00711433')
def water(G):
    g=G.at(1000)
    assert F(g(249)[0],Z)>F('.558') and F(g(250)[1],Z)<F('.561')
    sl=F('10.3'); sh=F('10.6')
    assert 4*(a/F('.48'))**2/(F('.2938')*F('.588'))>4
    assert 4*(F('.558')**2+F('.116')**2)/(F('.2508')*F('.502'))>sl
    assert 4*(F('.561')**2+F('.122')**2)/(F('.249')*F('.5002'))<sh
    # derivative of the kernel and endpoint values on [.249,b]
    d0=F('.249')*F('.5002')
    dx=4*(F('.561')+F('.122'))*5/d0+2*(F('.561')**2+F('.122')**2)/(d0*F('.5002'))
    assert dx<121 and dx*F('.0018')<sl
    assert k<4*(b-F('.249')) and b-k/sl>F('.249')
    ll,lh=logband(B,A)
    print('log',printq(ll),printq(lh,False),'certified cap x >=',printq(b-k/sh,False))
    wtlo=k*ll-k*k/(2*sl*(b-k/sl))
    wthi=k*lh-k*k/(2*sh*b)
    print('mean at k',printq(wtlo),printq(wthi,False))
    assert F('.000618')<wtlo<=wthi<F('.00061847149')
    assert 2*k>F('.007')*3*F('.286')
    assert 4*a>(12*F('.075'))**2
    assert a*4*F('.286')*lh<F('.286')**2
    for c,target in [(F('.000618'),F('.00000198112')),(F('.00061847149'),F('.00000198415'))]:
        base=c*c/ll
        gate=2*k*c-k*k*lh+k**3/(3*b*sh)
        print(c,'base up',printq(base,False,21),'gate down',printq(gate,True,21),
              'strict mass below',printq(c-(gate-target)/(2*k),False,18))
        assert base<target<gate
def crossing(G):
    # Find actual cap crossing using an interval, not an estimate of a root.
    Q=10**9
    M=512
    g=G.at(Q*M)
    def iband(x):
        w=(2*B*Q//N)-2*x
        z=x*M
        xl,xh=g(z)
        m=0;n=0
        for j in range(M):
            y=z+j*w
            yl=g(y)[0]
            yh=g(y+w)[1]
            assert 2*(y+w)+z<Q*M
            l=2*(xl**2+max(0,xl+yl-Z)**2)
            h=2*(xh**2+max(0,xh+yh-Z)**2)
            m+=S*l*Q*M*w//(Z**2*(y+w)*(Q*M-z-y-w))
            n+=ceil(S*h*Q*M*w,Z**2*y*(Q*M-z-y))
        return F(m,S),F(n,S)
    u=249000000
    v=249900000
    while v-u>1:
        x=(u+v)//2
        l,h=iband(x)
        if l>k:u=x
        elif h<k:v=x
        else:break
    assert iband(u)[0]>k>iband(v)[1]
    print('actual crossing',u,v,'unit 10^-9; I(x) left lower, right upper',
          printq(iband(u)[0]),printq(iband(v)[1],False))
if __name__=='__main__':
    G=Profile(masses())
    jmesh(G)
    water(G)
    crossing(G)
