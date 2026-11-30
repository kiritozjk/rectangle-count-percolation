"""B014: exact low-order monomial checks for the shorter parity gate."""
from itertools import combinations, product
from verify_p01_arbitrary_order import P, Q, cross

def moment(L, I):
    return sum(all(x[i] == '1' for i in I) for x in L)

def main():
    assert all(moment(P,I)==moment(Q,I) for d in (1,2) for I in combinations(range(6),d))
    assert (moment(P,(0,1,3)),moment(Q,(0,1,3)))==(0,1)
    for k in range(3,7):
        l=k-2; w=4+l; A=[]; B=[]
        for zz in product('01',repeat=l):
            z=''.join(zz); same=z.count('1')%2==l%2
            for L,base in ((A,P if same else Q),(B,Q if same else P)):
                for x in base: L.append(x[:3]+'1'+z+x[3:]+'1'+'0'*l)
        n=0
        for d in range(1,k+1):
            for I in combinations(range(2*w),d):
                assert moment(A,I)==moment(B,I)
                n+=1
        I=(0,1,w)+tuple(range(4,4+l))
        assert len(I)==k+1 and (moment(A,I),moment(B,I))==(0,1)
        assert (sum(cross(tuple(map(int,x)),w) for x in A),sum(cross(tuple(map(int,x)),w) for x in B))==(2,0)
        print(k,l,w,n,len(I),len(A),2,0)
if __name__=='__main__': main()
