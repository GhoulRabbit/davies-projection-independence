"""Finite checks for the Davies projection paper. Python 3.10+, standard library.
These are local consistency checks. Neither forcing nor a Hausdorff-dimension
argument can be certified by enumerating finite instances.
"""
from fractions import Fraction as F
from itertools import product
from random import Random

def conditional():
    # Independent positive weights on three tail atoms and three points.
    # For each choice of a conditioning event and a family of Borel covers
    # compare the probability-one section with weighted Fubini.
    W = (1, 3, 5)
    X = (2, 7, 11)
    def mass(mask, weights):
        return sum(w for j,w in enumerate(weights) if mask >> j & 1)
    n = 0
    for sets in product(range(8), repeat=3):
        for p in range(1,8):
            z = [i for i in range(3) if p>>i & 1]
            H = 7
            for i in z:
                H &= sets[i]
            for A in range(8):
                left = sum(W[i]*mass(A & ~sets[i],X) for i in z)
                right = sum(X[j]*sum(W[i] for i in z if not sets[i]>>j&1)
                            for j in range(3) if A>>j & 1)
                assert left == right
                assert (left==0) == (A & ~H==0)
                assert (A & ~H==0) == all(A & ~sets[i]==0 for i in z)
                n+=1
    # A point chosen after the tail need not belong to the probability-one set.
    assert (1 & 2)==0 and all(1<<i & A for i,A in enumerate((1,2)))
    print(n, 'conditional Fubini and fixed-witness comparisons; moving witness tested')

def cls(n):
    """Power of two lower endpoint of the class containing positive integer n."""
    assert n>0
    return 1 << (n.bit_length()-1)

def prune(h,w,edges):
    # Positive dyadic mass classes of the weighted incidence graph. Exact
    # integer arithmetic after the negligible weights in the proof are removed.
    total = sum(h)
    W = sum(w)
    mass = sum(h[i]*w[j] for i,j in edges)
    if not mass:
        return 0
    wc = {cls(b) for b in w if b}
    def m(v):
        return sum(h[i]*w[j] for i,j in edges if v<=w[j]<2*v)
    b = max(wc,key=m)
    assert m(b)*len(wc)>=mass
    row = [[j for j in range(len(w)) if b<=w[j]<2*b and (i,j) in edges]
           for i in range(len(h))]
    good = [i for i,r in enumerate(row) if h[i] and
            2*sum(w[j] for j in r)*total >= m(b)]
    assert 2*sum(h[i] for i in good)*W>=m(b)
    hc = {cls(h[i]) for i in good}
    a = max(hc,key=lambda u:sum(h[i] for i in good if u<=h[i]<2*u))
    P = [i for i in good if a<=h[i]<2*a]
    M = (m(b)+4*b*total-1)//(4*b*total)
    assert M>=1 and all(len(row[i])>=M for i in P)
    assert 4*a*len(P)*W*len(hc)>=m(b)
    assert 4*M*b*total>=m(b)
    return 1

def incidence():
    n=0
    h=(1,3,7)
    w=(2,5,6,17)
    for e in range(1,1<<12):
        edges={(r//4,r%4) for r in range(12) if e>>r&1}
        n+=prune(h,w,edges)
    rng=Random(79013)
    for _ in range(500):
        h=[rng.randrange(1,4000) for _ in range(11)]
        w=[rng.randrange(1,4000) for _ in range(13)]
        edges={(i,j) for i in range(11) for j in range(13) if rng.randrange(3)==0}
        n+=prune(h,w,edges)
    print(n,'weighted dyadic incidence prunings, including all nonempty 3 by 4 graphs')

def tubes():
    n=0
    for k in range(1,5):
        D=1<<k
        for i,j,b in product(range(D),range(D),range(-D,D)):
            x=F(3*i+1,3*D)
            y=F(3*j+2,3*D)
            v=F(2*b+1,2*D)
            c=y-v*x
            u=c//F(1,D)
            assert F(u,D)<=c<F(u+1,D) and F(b,D)<=v<F(b+1,D)
            assert y==v*x+c and int(D*x)==i and int(D*y)==j
            n+=1
    print(n,'dyadic point, slope, intercept and tube incidences with signed slopes')

def grid():
    s0=pos=0
    for n in range(1,13):
        for m in range(1,n+1):
            b=n-m
            for q in range(1,4*n+1):
                d=F(q,4)
                s=max(0,d-b)
                assert s<=m and s+b>=d
                for j in range(1,q):
                    t=F(j,4)
                    if t<=b:
                        assert b>=t
                        s0+=1
                        continue
                    u=t-b
                    assert 0<u<s<=m
                    assert m*m/u>m*m/s
                    assert (2+2/s)*s>1
                    assert (m/s)*s==m
                    pos+=1
    print(s0,'finite-slice cases and',pos,'strict grid-exponent comparisons')
if __name__=='__main__':
    assert __debug__
    conditional()
    incidence()
    tubes()
    grid()
    print('PASS. Finite checks only. No formal or independent verification is asserted.')

