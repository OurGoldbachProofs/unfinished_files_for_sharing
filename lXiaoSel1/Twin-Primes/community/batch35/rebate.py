"""B35: fixed-shift signed credit. Pure Python, no files written.
Rational upper price, integer lower sums for true first and second hits.
"""
from fractions import Fraction as Q
from math import prod
assert __debug__

N=480            # m exponents
R=13440          # n exponents
S=10**18
assert R%N==R%840==0 and N%32==0

def h(t):
    return 4*t-8*t*t

def continuous(J=2048):
    # Right upper endpoint for each additional h-increment; U at its left.
    a,b=Q(1,7),Q(1,5)
    cap=(1-h(b))*Q('3.243310')
    for i in range(J):
        z=a+(b-a)*i/J
        v=(Q(3,5)-3*z)/(Q(3,5)-z)
        assert 0<=v<=Q(3,8)
        base=Q(1)
        c=Q()
        for j in range(1,33):
            if j%2:c+=Q(2,j)
            base+=c*v**(j+1)/(j+1)
        U=Q(10,3)*(base+2*v**34/(1-v))
        dh=h(z+(b-a)/J)-(h(z) if i else 0)
        cap+=-(-dh*U*S//1)/Q(S)
    return cap

def stripe(i):
    # i/N <= u <= (i+1)/N is one genuine m-axis.
    if 10*i<N or 10*(i+1)>3*N:return 0,0,0
    l,r=i*(R//N),(i+1)*(R//N)
    score=[0]*3
    for j in range(R//8,5*R//24):
        # j/R <= v <= (j+1)/R. d and d0 in units 1/R.
        d1=5*R//8-r if l>=j+1 else 0
        d3=min(R-r-2*(j+1),(2*R+3*l-2*(j+1))//5)
        d=max(d1,d3)
        d0=3*R//5-j if 5*j<R else 2*(j+1)
        if d<=d0:continue
        assert 2*(j+1)<=d0<d<=4*j
        mode=0 if 7*j<R else (1 if 5*j<R else 2)
        g=(12*R**2//25 if mode<2 else R**2)
        if mode:g-=4*(j+1)*(R-2*(j+1))
        assert g>=0
        # B = d/(d-j) minus an upper bound for log((d-j)/j).
        z=d-2*j
        den=3*d*(d*d-z*z)
        num=6*z*(d*d-z*z)+2*z**3
        bnum=d*den-(d-j)*num
        bden=(d-j)*den
        assert bnum>0
        score[mode]+=2*S*g*(d-d0)*bnum//(R*(j+1)*d**2*bden)
    return tuple(score)

def pair():
    # First x in cell i, second y in cell j. Half area on the diagonal.
    C=0
    for j in range(R//7,(3*R//5-R//7)//3+1):
        for i in range(R//7,j+1):
            d=3*R//5-i-j-2
            if d<=2*(j+1): continue
            assert 20*(j+1)<4*R and d<4*j
            g=4*i*(R-2*i)
            C+=4*S*g*(d-2*(j+1))//(R*d**2*(i+1)*(j+1)*(1+(i==j)))
    return C

def measure():
    # Ordered simplex. For tied cells divide by the exact stabilizer.
    stripe_it=[stripe(i) for i in range(N)]
    first,mid,last=zip(*stripe_it)
    twin=pair()
    pairs=[int(1000*i>=153*N and 1000*(i+1)<=247*N)*twin for i in range(N)]
    vals=[0]*5
    count=0
    for i in range((N+49)//50,7*N//32):
        for j in range(i,(N-i)//3+1):
            for k in range(j,(N-i-j)//2+1):
                for s,vol in ((1,1),(2,4),(3,1)):
                    l=N-s-i-j-k
                    if l<k or 2*(l+1)>=N:continue
                    st=(1+(i==j))*(1+(j==k)+(i==k))*(1+(k==l)+(j==l)+(i==l))
                    den=st*3*(i+1)*(j+1)*(k+1)*(l+1)
                    w=2*S*vol*min(i,N//2-l-1)//den
                    count+=1
                    vals[0]+=w
                    for t,p in enumerate((first,mid,last,pairs),1):
                        vals[t]+=w*max(p[i],p[j],p[k],p[l])//S
    print('m cells; pair coefficient',count,twin/S)
    print('mass and credits in units 1/S',*vals)
    print('total signed credit',sum(vals[1:])/S)
    return vals

if __name__=='__main__':
    cap=continuous()
    print('continuous upper',float(cap))
    vals=measure()
    assert cap<Q('3.569899')
    assert vals[0]*10**6>387877*S
    assert sum(vals[1:])*10**8>146594*S
    assert (3573260-3569899)*vals[0]+10**6*sum(vals[1:])>Q(27696,10)*S
    print('against B34',float(Q(sum(vals[1:]),S)+(Q('3.57326')-cap)*Q(vals[0],S)))
