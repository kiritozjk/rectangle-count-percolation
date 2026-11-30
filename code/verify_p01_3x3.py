"""B006 exact 3x3 optimum certificate. No third-party packages required."""
from itertools import product, combinations
P=[[56,8],[60,4],[71,2],[94,7],[146,4],[167,10],[170,18],[222,8],[239,8],[244,3],[245,3],[246,12],[263,6],[307,1],[341,4],[350,7],[371,13],[403,8],[409,1],[411,4],[413,13],[449,2],[452,2],[453,4],[458,10],[494,8]]
Q=[[14,2],[31,4],[35,6],[114,1],[118,8],[154,4],[156,5],[157,3],[177,3],[178,4],[181,5],[186,4],[190,4],[198,3],[224,2],[227,2],[238,23],[250,4],[282,3],[309,4],[346,9],[349,8],[370,3],[373,4],[387,7],[392,2],[396,4],[398,2],[427,11],[455,6],[471,16],[472,4]]
D=[[0,210],[3,-210],[6,-105],[9,-19],[13,1],[15,-108],[16,-183],[17,14],[18,-5],[19,-22],[20,-37],[21,-85],[22,44],[23,14],[24,-21],[25,-14],[26,21],[28,63],[30,-21],[33,-140],[34,-86],[36,223],[37,618],[38,1255],[39,2016],[41,-30],[42,12],[43,22],[45,-54],[48,-242],[51,-70],[52,35],[54,-140],[55,-350],[56,-560],[57,-888],[58,-106],[60,178],[62,-15],[63,-170],[66,-140],[69,-14],[73,15],[75,-150],[76,-295],[78,-5],[79,20],[80,75],[81,125],[82,380],[84,-35],[86,35],[88,35],[90,-35],[93,-210],[96,-105],[99,-33],[102,-5],[104,-105],[105,-5],[106,-70],[107,-140],[108,32],[110,-105],[112,86],[113,-140],[115,102],[116,-5],[117,86],[119,32],[120,102],[121,-40],[125,-105],[126,-33],[128,-105],[130,72],[131,-33],[132,72],[135,-33]]
def cross(x):
    seen={i for i in (0,3,6) if x[i]}
    stack=list(seen)
    while stack:
        i=stack.pop()
        for j in range(9):
            if x[j] and j not in seen and abs(i//3-j//3)+abs(i%3-j%3)==1:
                seen.add(j);stack.append(j)
    return int(any(i%3==2 for i in seen))
def main():
    X=list(product(range(2),repeat=9))
    A=[[1]*512]
    for r in range(3):
        for s in range(r,3):
            for c in range(3):
                for t in range(c,3):
                    I=[i*3+j for i in range(r,s+1) for j in range(c,t+1)]
                    counts=[sum(x[i] for i in I) for x in X]
                    A.extend([[int(z==k) for z in counts] for k in range(1,len(I)+1)])
    A.extend([[x[i]*x[j] for x in X] for i,j in combinations(range(9),2)])
    C=list(map(cross,X))
    def mass(L,v): return sum(w*v[i] for i,w in L)
    assert len(A)==137
    assert all(w>0 and 0<=i<512 for L in (P,Q) for i,w in L)
    assert mass(P,A[0])==mass(Q,A[0])==170
    assert all(mass(P,v)==mass(Q,v) for v in A)
    assert (mass(P,C),mass(Q,C))==(144,42)
    for i in range(512):
        z=sum(w*A[j][i] for j,w in D)
        assert -350*C[i]<=z<=210-350*C[i]
    print("Exact optimum 3/5; 137 feature rows; 512 dual inequalities; crossing masses 144/170 and 42/170")
if __name__=="__main__": main()
