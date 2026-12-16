"""Optional live refresh. Save aggregates only, never overwrite the frozen pilot."""
import datetime, json, pathlib, sys, urllib.request

def collect():
    data={}
    for key,search in [('titles','title.search:cybernetics,'),('all','')]:
        url='https://api.openalex.org/works?filter='+search+'from_publication_date:1950-01-01,to_publication_date:2024-12-31&group_by=publication_year&per_page=100'
        with urllib.request.urlopen(url,timeout=45) as response:
            obj=json.load(response)
            rows=obj['group_by']
            counts={int(r['key']):r['count'] for r in rows}
            assert len(rows)==len(counts) and sum(counts.values())==obj['meta']['count']
            data[key]=dict(url=url,observed=datetime.datetime.now(datetime.timezone.utc).isoformat(),counts=counts)
    return data

if __name__=='__main__':
    with pathlib.Path(sys.argv[1]).open('x') as f:
        json.dump(collect(),f,indent=2,sort_keys=True)
