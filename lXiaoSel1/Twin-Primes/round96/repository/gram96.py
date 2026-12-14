"""Finite checks for gram.md. --source reads immutable blobs, not a Lean build."""
from hashlib import sha1
from subprocess import check_output
from pathlib import Path
import sys, os, math
from fractions import Fraction as Q
from collections import Counter
assert __debug__
def sources():
    git=Path(os.environ['TP_MAIN_RO'])
    pin='b7915e0f7172b5a939700f953cc5a8b577d6841e'
    checks=[
     ('TwinPrimes/ThinSwitchPartnerCollisions','f06d24ed0d839c315dc3c58f8ac7924192e9a196',{3:'collision_loss',16:'collision_count',29:'theorem Conjectures.TwinPrimes.ThinSwitchPartnerCollisions',34:'r ≠ 229',36:'r*q-2',55:'sum_fiberwise',68:'sum_mul_sq_le_sq_mul_sq',76:'collision_loss',78:'collision_count'}),
     ('TwinPrimes/CosinePlancherel','cfbf27229a8259024a7bf2d343c2e17bef115dbf',{3:'dft_sum_mul',10:'AddChar.sum_mulShift',80:'theorem Conjectures.TwinPrimes.CosinePlancherel',81:'f (j+2)',134:'dft_comp_neg',150:'dft_sum_mul'}),
     ('TwinPrimes/ShiftFourierPhase','7fac2d2258d4efcc5672b7f66af74598b6f1e2da',{3:'ShiftFourierPhase',7:'Equiv.addRight 2',9:'AddChar.map_add_eq_mul'}),
     ('Goldbach/SelbergSharpLargeSieve','2724c02cfefdd8b8e777b8b2b913dacc935613e8',{166:'def sieveHalfPhase',421:'def CircleSeparated',491:'cosecant_row_sum_bound',913:'cosecant_eigenvalue_bound',917:'kernel_eigenvalue_bound',944:'theorem cosecant_hilbert_bound',992:'sieve_phase_gram',1013:'twisted_cosecant_bound',1031:'cosecant_hilbert_bound',1054:'theorem sieve_pair_kernel',1068:'sieve_dual_energy_identity',1100:'theorem sieve_dual_energy_bound',1105:'twisted_cosecant_bound',1208:'sieve_dual_energy_bound',1212:'finite_matrix_duality'})]
    for name,pin2,marks in checks:
        b=check_output(['git','-C',str(git),'show',pin+':lean/Conjectures/'+name+'.lean'],env={**os.environ,'GIT_NO_LAZY_FETCH':'1'})
        code=sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        assert code==pin2,(code,name)
        lines=b.decode('utf8').splitlines()
        for k,t in marks.items():assert t in lines[k-1],(k,lines[k-1])
        print('pinned',name,code)
def prime_table(n):
    b=bytearray(b'\1')*(n+1);b[:2]=b'\0\0'
    for p in range(2,math.isqrt(n)+1):
        if b[p]:b[p*p::p]=b'\0'*len(b[p*p::p])
    return b
def collisions():
    X=2**20;Y=2*X;prime=prime_table(Y+2)
    w={};hits=set()
    for p in range(2,math.isqrt(Y)+1):
        if not (prime[p] and p!=229 and Y**9<=p**20 and p**100<=Y**49):continue
        assert p**25>X**11
        row={p*q for q in range(max(p,X//p)+1,Y//p+1) if prime[q] and prime[p*q-2]}
        assert not (row&hits)
        hits|=row;w[p]=len(row)
    assert all(j+2 not in hits for j in hits)
    bins=[[p for p in w if p%5==i] for i in range(5)]
    m=[Q(sum(w[p] for p in ps),len(ps) or 1) for ps in bins]
    col=sum(z*(z-1) for z in w.values())
    def E(a):return sum((z-a[p%5])**2 for p,z in w.items())
    assert E(m)==col+len(hits)-sum(len(ps)*mu**2 for ps,mu in zip(bins,m))
    maxratio=0
    for b in (m,[Q(round(mu)) for mu in m],[Q(1)]*5):
        assert E(m)<=E(b)
        for d in range(3,18):
            chi={p:1 if p%d<d//2 else -1 for p in w}
            base=sum(abs(bb)*abs(sum(chi[p] for p in ps)) for bb,ps in zip(b,bins))
            a=max(Q(0),abs(sum(w[p]*chi[p] for p in w))-base)
            assert a*a<=len(w)*E(b)
            if E(b)>0:maxratio=max(maxratio,a*a/(len(w)*E(b)))
    print('actual Y,rows,hits,col,E(m),max squared residual ratio',Y,len(w),len(hits),col,E(m),maxratio)
def cyclic():
    import numpy as np
    X=2**13;N=4*X;prime=prime_table(2*X+2);r=6
    ps=[p for p in range(2,math.isqrt(2*X)+1) if prime[p] and p**500>X**103]
    assert r<min(ps)
    for mode in (0,1):
        a=np.zeros((len(ps)*(2 if mode else 1),N),np.int64)
        for i,p in enumerate(ps):
            for q in range(X//p+1,2*X//p+1):
                n=p*q
                if not mode:a[i,n]=1
                elif prime[q] and q>p:
                    a[i,n]=prime[n-2];a[i+len(ps),n]=prime[n+2]
        delta=a@a.T
        offdiag=int(delta.sum()-delta.trace())
        if mode:assert offdiag==0
        else:assert offdiag>0
        v=sum(np.roll(a,-k,axis=1) for k in range(1,r+1))
        gram=v@v.T
        assert np.array_equal(np.diag(gram),r*np.diag(delta))
        cross=sum((r-k)*(a[:,k:]@a[:,:-k].T) for k in range(1,r))
        assert np.array_equal(gram,r*delta+cross+cross.T)
        F=np.fft.fft(a,axis=1)
        t=2j*np.pi*np.arange(N)/N
        K=abs(sum(np.exp(k*t) for k in range(r)))**2/r
        assert np.max(abs((F*K)@F.conj().T/N-gram/r))<1.e-8
        if mode:
            f=a.sum(axis=0)
            assert not (f*np.roll(f,-2)).any()
            assert np.max(abs(np.fft.fft(np.roll(f,-2))-np.exp(2*t)*F.sum(axis=0)))<1.e-8
            assert abs(np.dot(np.exp(2*t).real,abs(F.sum(axis=0))**2)/N)<1.e-8
        I=F[:,191:191+N//3];D=I@I.conj().T/I.shape[1]-delta
        eig,U=np.linalg.eigh(D)
        A=(U*np.sign(eig))@U.conj().T
        assert abs(np.trace(A@D)-np.abs(eig).sum())<1.e-8
        print('integer support, trace, offdiag, arc nuclear error (numerical)',mode,delta.trace(),offdiag,'%.10g'%np.abs(eig).sum())
def dual_bound():
    # Exact rational energies: the selected coefficients are DFTs of r slots.
    X=8192;r=6;ps=[7,11,13,17];qs=[19,23,29,31];U=16
    cases=0;maxratio=0
    for p in ps:
        for pp in ps:
            d=math.lcm(p,pp); residues=[n for n in range(d) if (-n-1)%p<r and (-n-1)%pp<r]
            assert len(residues)==(r if p==pp else r*r)
            xs=sorted(Q((j*d)%q,q) for q in qs for j in range(1,q))
            gaps=[v-u for u,v in zip(xs,xs[1:]+[1+xs[0]])]
            assert min(gaps)>=Q(1,4*U*U)
            coeff={q:(p*q%5-2)*(pp*q%5-2) for q in qs}
            energy=sum(c*c*Q(r,q)*(1-Q(r,q)) for q,c in coeff.items())
            for i in residues:
                ys=range(i,3*X+1,d)
                counts=Counter(tuple(int((-y-1)%q<r) for q in qs) for y in ys)
                lhs=sum(freq*sum(coeff[q]*(a-Q(r,q)) for q,a in zip(qs,key))**2 for key,freq in counts.items())
                rhs=(len(ys)+4*U*U)*energy
                assert lhs<=rhs
                if rhs:maxratio=max(maxratio,lhs/rhs)
                cases+=1
    print('conditioned progressions, max exact ratio',cases,maxratio)
if __name__=='__main__':
    if '--source' in sys.argv:sources()
    collisions();dual_bound();cyclic()
