"""R85c/e: independent rerun of the two placements and per-cell quadrature.
Only Python integers. Ratios w=(d-2r)/d, kappa=d/(2T-d).
Then 4r(T-r)=d(2T-d)(1-w)(1+kappa*w).
"""
assert __debug__
def cost(J,P,T,d,l):
    # Integrate the retained w..w^5 polynomial; Q=2T-d, C=Q-d.
    u=d-l
    Q=2*T-d
    C=Q-d
    h=10*u+24*C
    h=u*h+15*(d*Q+C*C)+5*Q*Q
    h=u*h+20*C*d*Q
    h=u*h+30*(Q*d)**2
    # Integrated polynomial = (d^2 u^2 h)/(60 d^6 Q^2).
    return 8*J**3*10**18*u*u*h//((J//14)**2*60*P*d**5*Q**3)
def rerun(R):
    J=14*R
    c=[0,0]
    total=[0,0]
    switch=[0,0]
    for j in range(R//5,4*R//15):
        t=14*j
        T=t+14
        H=maxT=min((J+T)//2,J-3*t//2)
        theta=min((J+t)//2,J-3*T//2)
        pstart=max(R//6,1+(H-t)//28)
        for i in range(pstart,R//5):
            p=14*i
            P=p+14
            assert 2*p+t>maxT
            levels=[theta-P-T,J-3*P-T]
            l=max(3*J//5-p-t,2*(T-p),(4*J-10*p-4*t)//7)
            # Both D and d below are common across the input axes at each fixed (p,t,r).
            switchCap=min(J-2*(P+T)+l//2,(10*(J-T)-22*P)//19)
            d0=min(levels)
            d1=min(levels[0],max(levels[1],switchCap))
            if d1<=l: continue
            assert 0<l<d1<p<t and 2*d1<3*l
            assert p+t+l>=3*J//5
            assert 7*l+10*p+4*t>=4*J and 2*p+l>=2*T
            assert d1+P+T<=theta
            if d1>d0:
                assert 2*(d1+2*P+2*T)<=2*J+l
                assert 19*d1+22*P+10*T<=10*J
                switch[int(d0<=l)]+=1
            x=cost(J,P,T,d1,l)
            c[1]+=1;total[1]+=x
            if d0>l:
                c[0]+=1
                total[0]+=x if d1==d0 else cost(J,P,T,d0,l)
    print('R',R,'count',c,'Q=1e18',total,'upgraded old / new',switch)
    return c,total

if __name__=='__main__':
    assert rerun(3000)==([4700,4955],[635266059577316,851498624851999])
    assert rerun(60000)==([2138122,2143444],[785483832409169,1011851410971509])
    print('PASS: ledgers alternative, not additive.')

