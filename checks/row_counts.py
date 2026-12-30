"""Direct row constructions, exact coefficient tests and signed-order recursion."""
from itertools import combinations
from functools import cache
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json

if not __debug__:
    raise SystemExit('Run with assertions enabled')
path=Path(__file__).resolve().parents[1]/'evidence'/'row_counts.json'


def C(x):
    return x*(x-1)//2


@cache
def signed(n,r,m):
    if not m or not r or r==n:
        return 0
    best=0
    for bit in (0,1):
        cap=comb(n-1,r-bit)
        if m<=cap:
            value=signed(n-1,r-bit,m)
        else:
            t=m-cap
            value=cap*(r-bit)*(n-1-r+bit)//2
            value+=t*(r if bit else n-r)+signed(n-1,r-1+bit,t)
        best=max(best,value)
    return best


def count(Y,k,B):
    lines=Counter(x-{a} for x in Y for a in x)
    penalty=sum(sum(i>=k for i in x)>1 for x in Y)
    return sum(map(C,lines.values()))-(B-1)*penalty


def constructions(r,B,q,f):
    k=B+r-2
    p=C(q)
    U=set(range(r-2))
    V=set(range(r-3))
    pairs=list(combinations(range(r-3,k),2))
    size=q*B+f
    L={frozenset(V|{k,i,j}) for i,j in pairs[:size]}
    G={frozenset(U|{i,j}) for i in range(k,k+q) for j in range(r-2,k)}
    G|={frozenset(U|{i,j}) for i,j in combinations(range(k,k+q),2)}
    G|={frozenset(U|{k+q,j}) for j in range(r-2,r-2+f-p)}
    assert len(L)==len(G)==size
    a=count(L,k,B)
    b=count(G,k,B)
    assert a==q*C(B)+p*(B-q+1)+C(f+p)+2*q*(f+p)
    assert b==q*C(B)+p*(2*B+q-1)+C(f-p)+q*(f-p)
    assert b-a==p*(B-q-1)-q*q*f
    if q==2:
        mixed={x for x in G if k+q not in x}
        T=(U-{r-3})|{r-2}
        mixed|={frozenset(T|{k,j}) for j in range(r-1,r-1+f-1)}
        assert len(mixed)==size and count(mixed,k,B)==b
    return a,b


def scans():
    tests=ties=0
    for r in (4,5,7):
        for B in (15,23,36,49,61,73,92):
            for q in range(2,9):
                for f in range(C(q),B-q-C(q)+1):
                    constructions(r,B,q,f)
                    tests+=1
                    ties+=int(q==2)
    return dict(constructions=tests,two_row_ties=ties)


def mixed_cost():
    checked=ties=0
    for q in range(2,121):
        p=C(q)
        for s in range(1,q):
            for t in (F(0),F(q-1,2*q),F(1,2)):
                L=(1+t)*p+2*q*t
                G=(2-t)*p+q*t
                upper=(2-t)*p-(1-2*t)*C(s)-(2-t)*(s-1)*(q-s)+2*s*t
                assert upper<=max(L,G)
                if t==F(q-1,2*q):
                    assert upper==G-F((q-s)*(q-s-1),2*q)-(2-t)*(s-1)*(q-s)
                if t and upper==max(L,G):
                    assert q==2 and s==1 and t==F(1,4)
                    ties+=1
                checked+=1
    return dict(mixed_tests=checked,meeting_ties=ties)


def compare():
    table=[]
    for r,k,q in ((4,18,2),(4,30,2),(4,36,3),(4,48,3),(4,52,4),(4,72,5)):
        B=k-r+2
        n=k+q+1
        N=comb(k,r)
        assert 2*N>comb(n,r)
        cross=C(q)*(B-q-1)//(q*q)
        for f in sorted({C(q),max(C(q),cross-1),cross,cross+1}):
            assert f>=C(q) and f+C(q)<=B-q
            a,b=constructions(r,B,q,f)
            y=q*B+f
            e0=r*(k-r)*N//2+(B-1)*y
            score=signed(n,r,N+y)
            assert score>=a+e0
            table.append([n,r,k,q,f,score-a-e0,b+e0-score])
        signed.cache_clear()
    return table


if __name__=='__main__':
    data=dict(**scans(),**mixed_cost(),samples=compare())
    if path.exists():
        assert json.loads(path.read_bytes())==data
    else:
        path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(data)
