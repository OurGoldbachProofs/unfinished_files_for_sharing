"""Three baseline rows. See local-triple-price.py and ../scout/k5-certificate.py."""
from fractions import Fraction as F
K=10**15
def baseline(v):
    M=400000
    a=M*v//100000
    assert 100000*a==v*M
    h=M//2
    def up(n,d): return -(-n//d)
    lo=[0]*a + [K*M//(i+1) for i in range(a,M)]
    hi=[0]*a + [up(K*M,i) for i in range(a,M)]
    lower={1:lo}
    upper={1:hi}
    ends={}
    for k in range(2,7):
        p=q=0
        bottom=[0]*M
        top=[0]*M
        for i in range(a,M):
            bottom[i]=k*p//(i+1)
            q+=hi[i-a]
            top[i]=up(k*q,i)
            p+=lo[i-a]
        ends[k]=F(k*p,M*K),F(k*q,M*K)
        if k<=3:
            lower[k],upper[k]=bottom,top
        lo,hi=bottom,top
    def cross(t,k,j,u,v):
        return F(sum(t[k][i]*t[j][M-i-1] for i in range(u,v)),K*K*M)
    B=1-ends[3][1]/3+cross(lower,2,1,2*a,h)
    I=ends[5][1]/120
    J=cross(lower,2,3,h,M-3*a)/6
    W4=cross(upper,3,1,3*a,h)/6
    W6=ends[6][1]/72
    top=bottom=top4=0
    for i in range(M//4,M-4*a):
        bmin=max(a,h-i-1)
        bmax=max(a,h-i)
        d3max=max(0,M-i-3*bmin-a)
        d4min=max(0,M-i-1-4*bmax)
        d4max=max(0,M-i-4*bmin)
        top4+=up(K*M*d4max**3,144*i*bmin**3*(bmin+d4max))
        top+=up(K*M*d3max**3,36*i*bmin*bmin*a*(bmin+d3max))
        bottom+=K*M*256*d4min**3//(144*(i+1)*(M-i)**4)
    U3=F(top,K)
    L4=F(bottom,K)
    k=F(3443,1000)
    C2=B+(k-1)*(-6*I+F(3,2)*J)-3*k*U3+6*k*L4-W4-W6
    # Log lower bound for 1 <= b/c by the positive series.
    def lg(b,c):
        assert b>=c>0
        r=(b-c)*K//(b+c)
        s=r
        z=0
        for j in range(1,20,2):
            z+=2*s//j
            s=s*r*r//(K*K)
        return z
    # t=sum, w=t-3nu, m=nu+u*w. t in [3nu,1/2] and u in [1/3,1].
    def gain(n):
        # Common grid length for m,t.
        D=3*M*n*n
        A=3*a*n*n
        J0=D//2
        dt=3*(h-3*a)*n
        ans=selected=0
        for i in range(n):
            w=i*dt
            W=w+dt
            t=3*A+w
            T=t+dt
            # lift u and u' are 1/3+2j/(3n), 1/3+2(j+1)/(3n)
            sm=up((D-t)*M,D)
            cost=K+up((D-t)*upper[2][sm],2*D)+up((D-t)*upper[3][sm],6*D)
            for j in range(n):
                l=n+2*j
                d=l+2
                m=A+l*w//(3*n)
                m1=A+d*w//(3*n)
                m2=A+d*W//(3*n)
                pr=min(lg(J0-m1,J0-t+m1),lg(J0-m2,J0-T+m2))
                diff=3443*pr//1000-cost
                if diff<=0:continue
                selected+=1
                q=min(lg(m,t-2*m),lg(t-m1-A,A))
                tm=T-A-l*W//(3*n)
                # integral of 3 * (price-cost)_+ dmu over this rectangle
                ans+=2*dt*w*D*q*diff//(n*tm*m2*(D-t)*K)
        print('n, selected, gain_low, total_low',n,selected,ans,(C2+F(ans,K))*K//1)
        return C2+F(ans,K)

    C1=B+(k-1)*(-6*I+J)-2*k*F(top4,K)
    return C1,C2,gain(128)
if __name__=='__main__':
    for v in (14975,14970,14965):
        print(v,'floor in units of 1e-15',*[n*K//1 for n in baseline(v)])
