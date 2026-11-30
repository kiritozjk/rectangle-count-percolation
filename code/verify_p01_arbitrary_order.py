"""T06 finite parity-gate witness checks, standard library."""
from itertools import product,combinations
from collections import Counter
P=['001011','010100','101010','101101','110011','110011']
Q=['001100','010011','101011','101011','110010','110101']
def cross(x,w):
    seen={i for i in (0,w) if x[i]}
    stack=list(seen)
    while stack:
        i=stack.pop()
        for j in range(2*w):
            if x[j] and j not in seen and abs(i//w-j//w)+abs(i%w-j%w)==1:
                seen.add(j);stack.append(j)
    return any(i%w==w-1 for i in seen)
def laws(k):
    l=k+1; A=[];B=[]
    for z in product((0,1),repeat=l):
        same=sum(z)%2==l%2
        for out,base in ((A,P if same else Q),(B,Q if same else P)):
            for x in base:
                out.append(tuple(map(int,x[:3]))+(1,)+z+tuple(map(int,x[3:]))+(1,)+(0,)*l)
    return 4+l,A,B
def main():
    for k in range(1,5):
        w,A,B=laws(k); nr=ns=0
        for r in range(2):
            for s in range(r,2):
                for c in range(w):
                    for t in range(c,w):
                        I=[i*w+j for i in range(r,s+1) for j in range(c,t+1)]
                        assert Counter(sum(x[i] for i in I) for x in A)==Counter(sum(x[i] for i in I) for x in B)
                        nr+=1
        for d in range(1,k+1):
            for I in combinations(range(2*w),d):
                assert Counter(tuple(x[i] for i in I) for x in A)==Counter(tuple(x[i] for i in I) for x in B)
                ns+=1
        assert (sum(cross(x,w) for x in A),sum(cross(x,w) for x in B))==(2,0)
        print(k,w,len(A),nr,ns,2,0)
if __name__=='__main__':main()
