"""Independent modular rank check for rectangle-count information (B007)."""
from itertools import product, combinations
def matrix(m,n):
    X=list(product((0,1),repeat=m*n))
    A=[[1]*len(X)]
    for r in range(m):
        for s in range(r,m):
            for c in range(n):
                for t in range(c,n):
                    I=[i*n+j for i in range(r,s+1) for j in range(c,t+1)]
                    counts=[sum(x[i] for i in I) for x in X]
                    A.extend([[int(z==k) for z in counts] for k in range(1,len(I)+1)])
    A.extend([[x[i]*x[j] for x in X] for i,j in combinations(range(m*n),2)])
    return A
def rank_mod(A,p=101):
    i=0
    for j in range(len(A[0])):
        k=next((k for k in range(i,len(A)) if A[k][j]),None)
        if k is None: continue
        A[i],A[k]=A[k],A[i]
        a=pow(A[i][j],-1,p)
        A[i]=[(x*a)%p for x in A[i]]
        for k in range(i+1,len(A)):
            a=A[k][j]
            if a: A[k]=[(x-a*y)%p for x,y in zip(A[k],A[i])]
        i+=1
        if i==len(A): break
    return i
def formula(m,n):
    T=lambda s:s*(s+1)*(s+2)//6
    L=lambda s:s*(s+1)//2
    B=lambda s:s*(s-1)//2
    return 1+m*n+T(m)*T(n)-L(m)*L(n)+B(m)*B(n)
if __name__=="__main__":
    for m,n in [(1,3),(2,2),(2,3),(3,3),(3,4)]:
        r=rank_mod(matrix(m,n))
        assert r==formula(m,n)
        print(m,n,r,2**(m*n)-r)
