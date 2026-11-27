from pathlib import Path
import re,json,hashlib,urllib.request,concurrent.futures
h=Path('source/terminal-original.html').read_text();data=json.loads(Path('source/terminal-data.json').read_text())
urls={v.split('/m/')[0] for v in data if isinstance(v,str) and v.startswith('https://a.storyblok.com/')};mapping={u:'/reference-media/'+hashlib.sha256(u.encode()).hexdigest()[:14]+'.'+u.split('.')[-1] for u in urls}
fail=[]
def get(item):
 u,path=item;p=Path('dist'+path);p.parent.mkdir(exist_ok=True)
 if p.exists():return
 try:
  with urllib.request.urlopen(u,timeout=60) as r:p.write_bytes(r.read())
 except Exception as e:fail.append((u,str(e)))
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:list(pool.map(get,mapping.items()))
Path('source/media-map.json').write_text(json.dumps(mapping,indent=2));print('Media',len(mapping),'failed',fail)
