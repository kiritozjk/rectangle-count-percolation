"""B008 exact Fourier-kernel cross-check, standard library."""
from itertools import combinations,product
from collections import defaultdict
from fractions import Fraction as F
from verify_p01_3x3 import cross as c33
from verify_p01 import cross as c23
def main():
    for m,n in [(2,2),(2,3),(3,3)]:
        N=m*n; X=list(product((0,1),repeat=N)); group=defaultdict(list)
        for k in range(3,N+1):
            for A in combinations(range(N),k):
                r=[i//n for i in A]; c=[i%n for i in A]
                group[(k,min(r),max(r),min(c),max(c))].append(A)
        def chi(A,x):return (-1)**sum(x[i] for i in A)
        R=[tuple(i*n+j for i in range(r,s+1) for j in range(c,t+1)) for r in range(m) for s in range(r,m) for c in range(n) for t in range(c,n)]
        features=[tuple(sum(x[i] for i in R0) for x in X) for R0 in R]
        pairs=list(combinations(range(N),2)); features += [tuple(tuple(x[i] for i in A) for x in X) for A in pairs]
        count=0
        for G in group.values():
            for A in G[1:]:
                z=[chi(A,x)-chi(G[0],x) for x in X]; assert sum(z)==0
                for v in features:
                    d=defaultdict(int)
                    for key,w in zip(v,z):d[key]+=w
                    assert not any(d.values())
                count+=1
        C=[int(x[0]*x[1] or x[2]*x[3]) if N==4 else int(c23(x)) if N==6 else c33(x) for x in X]
        loss=F(0)
        for G in group.values():
            v=[F(sum(y*chi(A,x) for x,y in zip(X,C)),len(X)) for A in G]
            mean=sum(v)/len(v); loss+=sum((z-mean)**2 for z in v)
        assert (count,loss)=={4:(3,F(0)),6:(32,F(1351,99840)),9:(429,F(1080543251,40148140032))}[N]
        print(m,n,'kernel basis directions',count,'crossing residual L2^2',loss)
if __name__=='__main__': main()
