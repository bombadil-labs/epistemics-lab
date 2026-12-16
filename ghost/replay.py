"""Recompute the hand-trace sensitivity and OpenAlex five-year rates offline."""
import csv,json,re
from pathlib import Path
from xml.etree import ElementTree

ROOT=Path(__file__).resolve().parent

def outline(name):
    d=ElementTree.parse(ROOT/name).getroot()[0].attrib['d']
    numbers=list(map(int,re.findall(r'\d+',d)))
    return list(zip(numbers[::2],numbers[1::2]))

def inside(x,y,p):
    return sum((a[1]>y)!=(b[1]>y) and
               x<a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1])
               for a,b in zip(p,p[1:]+p[:1]))%2==1

def census():
    with (ROOT/'centers.csv').open() as f:
        rows=list(csv.DictReader(f))
    points=[(int(r['x_px']),int(r['y_px'])) for r in rows]
    old,new=map(outline,['original.svg','gap.svg'])
    assert len(set(points))==len(points) and all(inside(*pt,old) for pt in points)
    assert all(inside(*pt,new)==(r['revised_cutout']=='retained') for pt,r in zip(points,rows))
    # This is sensitivity within the candidate list only.
    stable=[{inside(x+i,y+j,new) for i in range(-3,4) for j in range(-3,4)} for x,y in points]
    return len(points),sum(inside(*pt,new) for pt in points),sum(len(s)>1 for s in stable)

def rates():
    data=json.loads((ROOT/'counts.json').read_text())
    years={str(y) for y in range(1950,2025)}
    for k in ('all','titles'):
        assert set(data[k]['counts'])==years
    for start in range(1950,2025,5):
        hits,total=[sum(data[k]['counts'][str(y)] for y in range(start,start+5)) for k in ('titles','all')]
        assert 0<=hits<=total and total>0
        yield start,hits,total,round(1e6*hits/total,2)

if __name__=='__main__':
    print('candidates, retained, sensitive to ±3 px:',census())
    print('first year, matching works, all works, per million')
    for row in rates(): print(*row)
