"""R85e. Exact positive correction for a previously empty third mark."""
from fractions import Fraction as F
M=10**18
def corner(R):
    assert R%30==0
    J=14*R
    Z=8*J**3*M
    count=total=0
    for i in range(R//6,R//5):
        P=14*(i+1)
        for j in range(R//5,4*R//15):
            if 2*(2*i+j)<=min(R+j+1,2*R-3*j): continue
            T=14*(j+1)
            d=min(7*(R+j),14*R-21*(j+1),14*R-28*(i+1))-P-T
            l=max(14*(3*R//5-i-j),28*(j+1-i),2*(4*R-10*i-4*j))
            ha=min(7*(R+j),14*R-21*(j+1))-P-T
            d1=min(ha,J-2*P-2*T+l//2,(10*J-22*P-10*T)//19)
            d=max(d,d1)
            b=d-l
            if b<=0:continue
            assert 0<l<d<P<T and d<3*l//2
            U=d*(2*T-d)
            a=2*(T-d)
            # 60 U^2 d^2 times the integrated lower polynomial
            A=30*U*U*d*d+5*b*b*U*U
            A+=(20*a*b+15*b*b)*U*d*d
            A+=(15*a*a+24*a*b+10*b*b)*b*b*d*d
            count+=1
            total+=(Z*b*b*A)//(R*R*60*P*d**4*U**3)
    print('R, cells, numerator / 10^18',R,count,total,flush=True)
    return count,total
if __name__=='__main__':
    assert corner(3000)==(4955,851498624851999)
    assert corner(60000)==(2143444,1011851410971509)
