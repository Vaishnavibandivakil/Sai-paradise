from pathlib import Path
import re,urllib.request,concurrent.futures,urllib.parse,json
BASE='https://terminal-industries.com'
root=Path('dist');cache=Path('source/terminal-cache');cache.mkdir(exist_ok=True)
html=Path('source/terminal-original.html').read_text()
seen=set();fail=[]
def refs(text,origin):
 out=set()
 for v in re.findall(r'''["']([^"'\s]+)["']''',text):
  v=v.replace('\\/','/')
  if v.startswith('/_nuxt/') or v.startswith('/static/'):out.add(BASE+v)
  elif (v.startswith('./') or re.match(r'^[A-Za-z0-9_.-]+\.(?:js|css|woff2?)$',v)) and origin.endswith(('.js','.css')):out.add(urllib.parse.urljoin(origin,v))
 return {u for u in out if re.search(r'\.(?:js|css|woff2?|ttf|json|svg|png|jpe?g|webp|avif|mp4|webm|zip|bin|glb)(?:\?|$)',u)}
def fetch(u):
 path=urllib.parse.urlparse(u).path;p=root/path.lstrip('/');p.parent.mkdir(parents=True,exist_ok=True)
 try:
  if not p.exists():
   req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
   with urllib.request.urlopen(req,timeout=60) as r:p.write_bytes(r.read())
  if p.suffix in ['.js','.css','.json']:
   text=p.read_text();cp=cache/path.lstrip('/');cp.parent.mkdir(parents=True,exist_ok=True);cp.write_text(text);return refs(text,u)
 except Exception as e:fail.append((u,str(e)))
 return set()
pending=refs(html,BASE+'/')
for iteration in range(15):
 batch=pending-seen
 if not batch:break
 seen|=batch;pending=set()
 with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
  for result in pool.map(fetch,batch):pending|=result
 print('round',iteration,'downloaded',len(seen),'next',len(pending-seen),flush=True)
Path('source/mirror-report.json').write_text(json.dumps({'downloaded':sorted(seen),'failed':fail},indent=2))
print('failures',fail[:8],flush=True)
