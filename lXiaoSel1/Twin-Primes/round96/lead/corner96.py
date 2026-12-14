"""R96a. Exact positive correction for a previously empty third mark."""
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
            l=max(14*(3*R//5-i-j),28*(j+1-i),2*(4*R-10*i-4*j))
            d=min(7*(R+j),14*R-21*(j+1))-P-T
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
if __name__=="__main__":
    assert corner(6000)==(20918,1688041756196353)
    assert corner(24000)==(341921,1766048325666153)
    assert corner(60000)==(2146102,1781960523630549)

