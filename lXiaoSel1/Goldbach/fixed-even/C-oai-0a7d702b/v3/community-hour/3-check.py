"""Finite checks for V3 family 3. Standard-library, no acceptance claims."""
from math import gcd
from itertools import product
from fractions import Fraction as R

if not __debug__:
    raise RuntimeError("Assertions required")


def inv(a, m):
    return pow(a, -1, m)


def first():
    # Scan all compatible x classes modulo q*i*s once by lifting the base class.
    # The complete character on each of the four sets is computed exactly as
    # zero or the common phase times the cardinality of the progression.
    ctr = [0]*8
    N = 26
    for (a, b), (i, s), j, n, f in product(
            ((5, 11), (11, 5)), ((7, 17), (17, 7)), (1, 3, 9, 19), range(1, 133), (-5, -2, -1, 1, 2)):
        for D in (1, i, s, i*s, a):
            q0 = a*D
            q = q0*j
            A = N*(b-a)
            y = n-q*f
            if y <= 0 or gcd(n, q*i*y)>1 or gcd(y, q*s)>1 or gcd(q0*i*s, b*A)>1:
                continue
            c = b*n*s
            z = y-n*s*inv(s,b)
            if f%b == 0:
                assert gcd(z,c) == b or gcd(z,c)%b == 0
                ctr[-1] += 1
                continue
            x0 = A*inv(b*n,q0)%q0
            l = [x for x in range(x0,q,q0) if (n*x-N)%(a*j)==0]
            assert len(l)==1
            classes = [[],[],[],[]]
            for x in range(l[0],q*i*s,q):
                assert (y*x-N)%(a*j)==0 and (b*y*x-A)%q0==0
                I,S = (b*n*x-A)%(q0*i)==0, (b*y*x-A)%(q0*s)==0
                for v,ok in enumerate((I and S,I,S,True)):
                    if ok: classes[v].append(x)
            mu, = classes[0]
            assert (b*n*mu-A-q*i*A*f*inv(z*i,c)-q0*i*c*N*inv(c*D*i,j))%(b*n*q*i*s)==0
            for h in (0,-1,i,s,i*s,-3*i,2*s,2*i*s+1):
                ans=0
                for li,den,sgn in zip(classes,(1,s,i,i*s),(1,-1,-1,1)):
                    assert len(li)==den and all((x-mu)%(q*i*s//den)==0 for x in li)
                    ans += sgn*(h%den==0)
                assert ans==(h%i!=0 and h%s!=0)
            for v,ok in enumerate((True, n%b==0, n%(b*b)==0, y%b==0, D==i*s, j==9, gcd(j,A)>1)):
                ctr[v]+=ok
    assert min(ctr)>0
    print("first incl b|n, b^2|n, b|y, is|D, j=9, (j,A)>1, rejected",ctr)
    for n,y in ((1,166),(311,421)):
        a,b,q,i,s=5,7,55,19,23
        A=N*(b-a)
        f=(n-y)//q
        c=b*n*s
        bad=A*f*inv(y*i,c)%c
        good=A*f*inv((y-n*s*inv(s,b))*i,c)%c
        print("withdrawn", bad, (A+q*i*bad)%(b*n), "repaired",good,(A+q*i*good)//(b*n))
        assert (A+q*i*bad)%(b*n) and (A+q*i*good)%(b*n)==0


def second():
    count=0
    for J,b,s,n in product((1,5,7),(5,7,11),(3,13),range(1,33)):
        c=b*n*s
        if gcd(J,c)>1: continue
        v=-inv(s,b)
        v+=b*((inv(s,J)*(b-1)-v)*inv(b,J)%J)
        shift=n*s*v
        assert (b*inv(s,J)-v-inv(s,J*b))%(J*b)==0
        residues=set()
        for y in range(n%J,J*c,J):
            z=y-n*s*inv(s,b)
            Y=(y+shift)%(J*c)
            assert Y%J==(b*n)%J and (Y-z)%c==0
            if gcd(z,c)>1: continue
            t=Y*inv(J,c)%c
            # t is the final Kloosterman variable. h'=h is allowed.
            assert (inv(z,c)-inv(J*t,c))%c==0
            assert (y-J*t-n*s*inv(s,J*b))%(J*c)==0
            residues.add(t)
            count+=1
        assert residues=={v for v in range(c) if gcd(c,v)==1}
    print("second all unit classes",count)
    # Twists in the k-column for two different b's cannot be a single tensor.
    s=13
    assert (7*inv(s,5)-5*inv(s,7))%35!=0


def pos(z):
    return max(R(0),z)


def bounds():
    theta=R(7,32)
    vals=[]
    for t,d,h in product(map(R,(".14868",".156")),map(R,(".500001",".547")), (0,1)):
        p=R(".438") if h else R(".5")-t/2-R(".00002")
        e=p-R(".401")
        f,h=p-d+t-e,p+d+t-1
        assert 0<e<R(".0676") and 0<f<R(".0676") and 0<h<t
        B=pos(2*p+t-1)
        vals.append([f+h-t,f+2*h-p-t,p+d+3*t-R("1.5")+B+theta*(1-p-d),2*p+2*d+2*t-R("2.5")+B])
    print("integer",*[max(t) for t in zip(*vals)])
    for tag,rho,u,pl,ph,dl,dh,tl,th,tau in (
            ("fixed",0,".15",".4299",".4301",".5001",".5003",".080",".0802","0"),
            ("narrow",1,".063",R(1,3)-R(".00001"),R(1,3)+R(".00001"),".500002",".500010",".16670",".16671","0"),
            ("wide",1,".059",R(1,3)-R(".0005"),R(1,3)+R(".0005"),".50005",".50030",".168",".1682","0"),
            ("Selberg",1,".0416",".3829",".3831",".5001",".5003",".1449",".1451",".0208"),
            ("Jordan",0,".1663",".4299",".4301",".50005",".50030",".0799",".0801",".003")):
        vals=[]
        for U,p,d,t,j in product((R(0),R(u)),(R(pl),R(ph)),(R(dl),R(dh)),(R(tl),R(th)),(R(0),R(tau))):
            if tag=="fixed" and not U: U=R(".149")
            d+=j
            f,h=p-d+t,p+d+t-1
            assert 0<f<(R(".04") if R(tau) else R(".02")) and 0<h<t and j<t
            assert t>U if rho else True
            m=2*p+t+rho*U-1
            z=[m+2*j, rho*U+f+2*h-p+2*j]
            for i in (0,1):
                D=(2*p+2*d+4*t-3 if i else p+d+6*t-2)+(3-rho)*U
                sing=pos(R(".5")-(3-i)*t-R(3-rho,2)*U)
                z.append(D+sing+(1-rho)*theta*U+(pos(m) if i else max(theta*(1-p-d),m))+4*j)
            vals.append(z)
        assert max(map(max,vals))<0
        print(tag,*[max(t) for t in zip(*vals)])
    p,d,t,U=R(1,3),R(".50005"),R(".168"),R(".150")
    m=2*p+t+U-1
    loss=p+d+6*t-2+2*U+max(theta*(1-p-d),m)
    print("withdrawn wide point, determinant, squared loss, half",m,loss,loss/2)
    assert m<0 and R(".088")<loss/2<R(".09")


if __name__=="__main__":
    first()
    second()
    bounds()
