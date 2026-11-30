"""B009 exact arithmetic for uniform finite-energy finite-grid bounds."""
from fractions import Fraction as F
def bounds(n):
    M=(n-1)//50
    assert n>=152 and M>=2
    e=F(1,10**7); D=305**2-1
    low=1-2*F(2,3)**12-(2279+49*37)*e
    assert low>F(98,100) and D*e<1
    a=F(M+1,50)*F(4,25)**(M-2)
    ell=max(0,(n-303+151)//152)
    b=n*n*e*(D*e)**ell
    return a,b,max(F(0),1-a-b)
if __name__=='__main__':
    for rem in range(1,50):
        M=3; N=50*M
        for j in range(M+1):
            ys=range(max(0,50*j-18),min(N,50*j+18)+1)
            assert len(ys)<=37
            assert all(abs(y-50*j)<=18 for y in ys)
            assert all(abs(y-50*k)>18 for y in ys for k in range(M+1) if k!=j)
            if j<M: assert min(N,50*j+18)+1<max(0,50*(j+1)-18)
    for n in (301,501,1001,2001):
        a,b,l=bounds(n)
        print(n,'P failure <=',float(a),'Q crossing <=',float(b),'gap >=',float(l))
