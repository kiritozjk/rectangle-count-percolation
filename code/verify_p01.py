"""Exact integer verification for P01. Python standard library only."""
from collections import Counter
from itertools import combinations, product
from math import comb

P = {"001011": 1, "010100": 1, "101010": 1, "101101": 1, "110011": 2}
Q = {"001100": 1, "010011": 1, "101011": 2, "110010": 1, "110101": 1}
R = [tuple(i*3+j for i in range(r,s+1) for j in range(c,t+1))
     for r in range(2) for s in range(r,2)
     for c in range(3) for t in range(c,3)]

def hist(D, idx, ordered=False):
    out = Counter()
    for x,w in D.items():
        v = tuple(int(x[i]) for i in idx)
        out[v if ordered else sum(v)] += w
    return out

def cross(x):
    x = list(map(int,x))
    seen = {i for i in (0,3) if x[i]}
    stack = list(seen)
    while stack:
        i = stack.pop()
        for j in range(6):
            if x[j] and j not in seen and abs(i//3-j//3)+abs(i%3-j%3)==1:
                seen.add(j)
                stack.append(j)
    return bool(seen & {2,5})

def g(x):
    a,b,c,d,e,f = map(int,x)
    T = a+b+c+d+e+f
    return (-(b+e)+a*b+b*c+d*e+e*f-a*d-c*f+b*e+a*b*c+d*e*f
            -2*(a*b*d*e+b*c*e*f)+comb(T,4)-2*comb(T,5))

def main():
    assert sum(P.values()) == sum(Q.values()) == 6
    assert len(R) == 18 and all(hist(P,r)==hist(Q,r) for r in R)
    pairs = list(combinations(range(6),2))
    assert len(pairs) == 15 and all(hist(P,p,True)==hist(Q,p,True) for p in pairs)
    masses = [sum(w*cross(x) for x,w in D.items()) for D in (P,Q)]
    assert masses == [2,0]
    residual = Counter(3*cross(x)-g(x) for x in product("01",repeat=6))
    assert residual == {0:33,1:31}
    print("18/18 rectangles; 15/15 pairs; crossing masses", masses, "/ 6")
    print("Exact residual histogram:", dict(sorted(residual.items())))

if __name__ == "__main__":
    main()
