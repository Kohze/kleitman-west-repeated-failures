"""Exact integer count of wins. Walk through simultaneous row breakpoints."""
from pathlib import Path
import json

if not __debug__:
    raise SystemExit('Run with assertions enabled')


def C(x):
    return x*(x-1)//2


def positive(value,slope,length):
    if slope<0:
        return positive(value+(length-1)*slope,-slope,length)
    if slope==0:
        return length if value>0 else 0
    return min(length,max(0,length-((-value)//slope+1)))


def scan(a):
    B=a**3
    stop=a**5
    i=j=y=total=pieces=ties=0
    while y<=stop:
        left=i*B-C(i)
        right=j*B+C(j)
        end=min(stop,left+B-i-1,right+B+j-1)
        l=y-left
        g=y-right
        assert 0<=l<B-i and 0<=g<B+j and y<=end
        low=i*C(B)+C(i)*(B-i+1)+C(l)+2*i*l
        high=j*C(B)+C(j)*(2*B+j-1)+C(g)+j*g
        delta=high-low
        slope=g+j-l-2*i
        length=end-y+1
        total+=positive(delta,slope,length)
        ties+=length-positive(delta,slope,length)-positive(-delta,-slope,length)
        pieces+=1
        y=end+1
        if y==left+B-i:
            i+=1
        if y==right+B+j:
            j+=1
    return [B,stop,pieces,total,ties-1]


def brute(a):
    B=a**3
    limit=a**5
    def scores(sign):
        score=0
        out=[]
        for i in range(B):
            if i:
                score=i*C(B)+C(i)*(B-i+1 if sign<0 else 2*B+i-1)
            for x in range(B+sign*i):
                out.append(score+C(x)+(2 if sign<0 else 1)*i*x)
                if len(out)==limit+1:
                    return out
    ds=[v-u for u,v in zip(scores(-1),scores(1))][1:]
    return [sum(x>0 for x in ds),ds.count(0)]


if __name__=='__main__':
    for a in range(3,14):
        assert scan(a)[-2:]==brute(a)
    report=[scan(a) for a in [10,20,50,100,200,500,1000]]
    out=Path(__file__).resolve().parents[1]/'evidence'/'growing_rows.json'
    if out.exists():
        assert json.loads(out.read_bytes())==report
    else:
        out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    for B,stop,pieces,total,ties in report:
        print(B,stop,pieces,total,ties,round(total/stop,8))
