"""Aggregate phrase breadth on a current Community Archive export. No row outputs."""
import json
from datetime import datetime, timezone
import duckdb

TERMS={'cybernetics':r'\bcybernetics\b','feedback loops':r'\bfeedback[ -]loops?\b',
       'complex systems':r'\bcomplex systems?\b','systems thinking':r'\bsystems thinking\b'}

def stats(db):
    db.execute("SET TimeZone='UTC'")
    before=db.execute("SELECT count(*) FROM posts WHERE created_at < DATE '2006-01-01'").fetchone()[0]
    db.execute("""CREATE TEMP TABLE eligible AS
      SELECT account_id, lower(full_text) AS body FROM posts
      WHERE created_at >= DATE '2020-01-01' AND created_at < DATE '2026-01-01'
      AND retweeted_tweet_id IS NULL AND account_id IS NOT NULL
      AND full_text IS NOT NULL AND NOT starts_with(full_text,'RT @')""")
    n,active=db.execute('SELECT count(*),count(DISTINCT account_id) FROM eligible').fetchone()
    if active<20: raise ValueError('small population')
    result={}
    for label,pattern in TERMS.items():
        # Prefilter to reduce regex cost. Constants only.
        posts,authors,repeat=db.execute("""SELECT sum(n),count(*),count(*) FILTER(WHERE n>=2)
          FROM (SELECT account_id,count(*) AS n FROM eligible
          WHERE contains(body,?) AND regexp_matches(body,?) GROUP BY account_id)""",
          [label.split()[0],pattern]).fetchone()
        if authors>=20:
            result[label]=dict(posts=posts,accounts=authors,repeat_accounts=repeat if repeat>=20 else None)
    return dict(pre_2006_rows=before,eligible_posts=n,active_accounts=active,terms=result)

def analyze(path):
    with duckdb.connect(config={'threads':3,'memory_limit':'2GB','temp_directory':str(path.parent/'spill')}) as db:
        db.read_parquet(str(path)).create_view('posts')
        return stats(db)

if __name__=='__main__':
    from access import latest
    with latest() as (path,tag,meta):
        result=analyze(path)
    print(json.dumps(dict(export=tag,accessed=datetime.now(timezone.utc).isoformat(),**result),indent=2))
