"""Exact finite checks for the explicit infinite-field embedding."""
from itertools import product
from fractions import Fraction
from verify_p01 import cross, main as base_check

def main():
    base_check()
    regions = {}
    for i,j in product(range(-1,2),repeat=2):
        x,y = 50*i,50*j
        for k,S in [('V',set(product(range(-18,19),repeat=2))),
                    ('H',set(product(range(19,32),range(-17,18)))),
                    ('N',set(product(range(-17,18),range(19,32))))]:
            regions[i,j,k] = {(x+a,y+b) for a,b in S}
    neighbors = [(1,0),(-1,0),(0,1),(0,-1)]
    for k,S in regions.items():
        for l,T in regions.items():
            if k>=l:
                continue
            assert not S&T
            adj = any((x+dx,y+dy) in T for x,y in S for dx,dy in neighbors)
            if adj:
                v,e = (k,l) if k[2]=='V' else (l,k)
                assert v[2]=='V' and ((e[2]=='H' and v[:2] in [e[:2],(e[0]+1,e[1])]) or
                    (e[2]=='N' and v[:2] in [e[:2],(e[0],e[1]+1)]))
    for z in map(''.join,product('01',repeat=6)):
        wet = {(x,y) for x in range(19,32) for y in range(2)
               if x not in (24,25,26) or z[y*3+x-24]=='1'}
        seen = {(x,y) for x,y in wet if x==19}
        stack = list(seen)
        while stack:
            x,y = stack.pop()
            for dx,dy in neighbors:
                q = x+dx,y+dy
                if q in wet and q not in seen:
                    seen.add(q)
                    stack.append(q)
        assert any(x==31 for x,y in seen)==cross(z)
    eps = Fraction(1,10**7)
    lower = 1-2*Fraction(2,3)**12-2279*eps
    assert lower>Fraction(98,100)
    assert (205**2-1)*eps<1
    print('27 regions checked; all 64 strip states checked')
    print('Good-node probability lower bound:',lower)
    print('Noise degree times epsilon:',(205**2-1)*eps)

if __name__=='__main__':
    main()
