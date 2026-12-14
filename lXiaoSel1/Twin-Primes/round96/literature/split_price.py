"""R96-L4b. Same-domain cut selection. No payment for deleting a prefix twice."""
from right_min import F, loglo, costs
M_E=[61981787542,46013768934,34553971768,26185527843,19990426961,15365685883,11891547180,9267634076,7277828552,4608276361,3040092009]
T36=[51346047,51346047,51346047,55698642,59631584,63204951,66468947,69465546,72230015,77177612,81503353] # 40,45: see note before use
T37=[37626628102,42363020398,46558293085,50655114057,53763676251,57011784339,60290647976,62237739836,65032318373,69049988182,72514905086]
V=[40,45,50,55,60,65,70,75,80,90,100]
P=F('2.86824473')
A=F('3.85059995')
def prefix(v,C):
    c=F(1,v)
    assert c<F(74,1000)
    return 4*sum(max(0,min(c,F(i+1,1000))-F(i,1000))*(F(55*u,10**8)+F('.028357322')) for i,u in enumerate(C))+F('3.6')*(c+F('.4')*loglo(3/(3-5*c)))
def flo(z):return z*10**10//1
def put(z,upper=False):
    t=-flo(-z) if upper else flo(z)
    a,b=divmod(abs(t),10**10)
    return ('-' if t<0 else '')+str(a)+'.'+str(b).zfill(10)
def main():
    vals=costs('M')
    assert len(vals)==74
    print('V  L-down  Pcut-up  T*-down  gain36-down  floor36-down  gain37-down  floor37-down')
    for v,e,y,z in zip(V,M_E,T36,T37,strict=True):
        pre=prefix(v,vals)
        t=4-F(8,v)-F(e,10**12)+pre-A
        print(v,put(pre),put(P-pre,True),put(t),*[s for x in [F(y,10**9) if v>=50 else None,F(z,10**12)] for s in ([put(t-x),put(A-P+t-x)] if x else ['--','--'])])
if __name__=='__main__':main()
