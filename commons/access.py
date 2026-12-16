"""Read the current export. Run from disposable storage outside any backup roots."""
from contextlib import contextmanager
import hashlib, json, re, tempfile, urllib.request
from pathlib import Path

BASE='https://fabxmporizzqflnftavs.supabase.co/storage/v1/object/public/community-archive-public-export/'
def current():
    with urllib.request.urlopen(BASE+'latest.json',timeout=40) as f:
        pointer=json.load(f)
    tag=pointer['export_id']
    if not re.fullmatch(r'[0-9TZ-]+',tag): raise ValueError('unexpected export ID')
    root=BASE+'v1/'+tag+'/'
    if pointer['manifest_url']!=root+'manifest.json': raise ValueError('unexpected manifest path')
    with urllib.request.urlopen(root+'manifest.json',timeout=40) as f:
        m=json.load(f)
    if m['export_id']!=tag: raise ValueError('export changed')
    return tag,root,m['files']['tweets']

@contextmanager
def latest():
    tag,root,meta=current()
    with tempfile.TemporaryDirectory(prefix='archive-study-') as temp:
        path=Path(temp)/'tweets.parquet'
        h=hashlib.sha256()
        with urllib.request.urlopen(root+'tweets.parquet',timeout=120) as src,path.open('wb') as dst:
            while block:=src.read(1024*1024):
                h.update(block)
                dst.write(block)
        if path.stat().st_size!=meta['bytes'] or h.hexdigest()!=meta['sha256']:
            raise ValueError('incomplete download or bad checksum')
        if current()[0]!=tag: raise ValueError('refresh required')
        yield path,tag,meta
        if current()[0]!=tag: raise ValueError('discard and refresh')
