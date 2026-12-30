"""Finite tests of cancellation and of the single-exterior comparison.
Python 3.11, standard library. The programs do not assume optimality
except when consulting the previously published finite example."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import json
if not __debug__:raise SystemExit("Enable assertions.")
stats=Counter()

def lex(B,m):
    a=0
    z=0
    while m>=B-a and a<B:
        s=B-a
        z+=comb(s,2)+2*a*s
        m-=s
        a+=1
    assert 0<=m<B-a or (m==0 and a==B)
    return z+comb(m,2)+2*a*m

def optimize(B):
    # For i remaining links, allow every next length from zero to the
    # cap. The running maximum removes one loop over the possible caps.
    d=B//3
    limit=min(comb(B+1,2)//3,max(B*3,B*B//500))
    L=[lex(B,x) for x in range(limit+1)]
    impossible=-10**10
    last=[[0]*(limit+1)]+[[impossible]*(limit+1) for _ in range(limit)]
    for i in reversed(range(d)):
        fresh=[]
        for y in range(limit+1):
            row=[]
            best=impossible
            for z in range(y+1):
                best=max(best,L[z]+i*z+last[y-z][z])
                row.append(best)
            row.extend([best]*(limit-y))
            fresh.append(row)
        last=fresh
    for y in range(limit+1):
        assert last[y][-1]==L[y],(B,y,last[y][-1],L[y])
        stats["packed_sizes"]+=1

def score(F):
    count=Counter(frozenset(S-{a}) for S in F for a in S)
    return sum(comb(z,2) for z in count.values())

def check(F,trade):
    X,Y,U,V=trade
    assert X!=Y and U!=V and X in F and Y in F and U not in F and V not in F
    assert X|Y==U|V and X&Y==U&V
    stats["valid_trades"]+=1

def exception(k):
    A=set(range(1,k+1))
    u,v=k+1,k+2
    W=frozenset((1,2,u,v))
    F={frozenset(x) for x in combinations(A,4)}
    F.update(frozenset((1,2,x,y)) for x,y in combinations(range(3,k+3),2))
    assert (len(F),score(F))=={10:(227,2712),11:(349,4863)}[k]
    trade=(W,frozenset((3,4,5,6)),frozenset((1,3,4,u)),frozenset((2,5,6,v)))
    check(F,trade)
    G={frozenset(x) for x in combinations(range(1,k+3),4)}-F
    check(G,trade[2:]+trade[:2])
    if k==10:
        for H,c in ((F,trade),(G,trade[2:]+trade[:2])):
            case={x|{13} for x in H}
            check(case,tuple(x|{13} for x in c))
            assert (len(case),score(case)) in [(227,2712),(268,3368)]
        for r in range(5,8):
            ground=set(range(1,k+3))
            base={frozenset(x) for x in combinations(ground,r)}
            F=base|{x|{k+3} for x in F}
            trade=tuple(x|{k+3} for x in trade)
            check(F,trade)
            k+=3

def random_case(r,k,extra):
    A=frozenset(range(k))
    W=frozenset(range(r-extra))|frozenset(range(k,k+extra))
    P=frozenset(sorted(W)[-1:]+sorted(W)[:1])
    Q=W-P
    assert P-A and Q-A and len(P)==2
    K=A-W
    U=[P|set(x) for x in combinations(sorted(K),r-2)]
    V=[Q|set(x) for x in combinations(sorted(K),2)]
    assert not (set(U)&set(V)) and W not in set(U+V)
    B=k-r+2
    choices=U+V
    rng.shuffle(choices)
    y=rng.choice((comb(B,2),1,rng.randint(1,comb(B,2))))
    Y=set(choices[:y-1])|{W}
    good=total=0
    for T in combinations(sorted(K),r):
        for S in combinations(T,2):
            a=P|(set(T)-set(S))
            b=Q|set(S)
            total+=1
            if a in Y or b in Y:continue
            assert a!=b and a|b==W|set(T) and not a&b
            good+=1
    assert good>0 and (total-good)*comb(B,2)<=(y-1)*total
    stats['draws']+=total
    stats['successful_draws']+=good
    stats['sampled_families']+=1

if __name__=="__main__":
    rng=Random(30122026)
    for B in range(6,47):optimize(B)
    for k in (10,11):exception(k)
    for r in range(4,8):
        for k in range(2*r-2,2*r+2):
            for e in range(2,r+1):
                random_case(r,k,e)
    print(json.dumps(stats,indent=2,sort_keys=True))
