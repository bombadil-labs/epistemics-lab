"""Replay 15 five-year rates for each dated query variant. Offline."""
import json, pathlib
DATA=json.loads((pathlib.Path(__file__).parent/'variants.json').read_text())
PAIRS={'noun':'all','either':'all','noun_en':'all_en','either_en':'all_en',
       'noun_en_article':'all_en_article','either_en_article':'all_en_article'}

def rates(name):
    # A year missing from a grouped response has no matching works.
    total=lambda key,start: sum(DATA[key]['counts'].get(str(y),0) for y in range(start,start+5))
    return [(s,total(name,s),total(PAIRS[name],s),1e6*total(name,s)/total(PAIRS[name],s)) for s in range(1950,2025,5)]

if __name__=='__main__':
    for name in PAIRS:
        rows=rates(name)
        print(name,'| 2020-24 / 1965-69:',round(rows[-1][3]/rows[3][3],3))
        for s,hits,works,rate in rows: print(' ',s,hits,works,round(rate,2))
