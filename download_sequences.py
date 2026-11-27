from pathlib import Path
import urllib.request,concurrent.futures,json
base='https://terminal-industries.com';root=Path('dist');urls=[]
for folder,pattern,count in [('home/desktop','hero_anim_desktop_60_',410),('home/mobile','hero_anim_mobile_60_',409),('solutions','',272)]:
 urls += [f'/static/frames/{folder}/webp/{pattern}{i}.webp' for i in range(count)]
urls+=['/_nuxt/video-sequence.worker-B5BJOqje.js']
fail=[];done=0
def get(path):
 p=root/path.lstrip('/');p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():return
 for attempt in range(3):
  try:
   with urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'Mozilla/5.0'}),timeout=50) as r:p.write_bytes(r.read())
   return
  except Exception as e:
   if attempt==2:fail.append((path,str(e)))
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as pool:
 for _ in pool.map(get,urls):
  done+=1
  if done%100==0:print('Animation assets',done,'/',len(urls),flush=True)
print('Complete; failed',fail,flush=True)
Path('source/sequence-report.json').write_text(json.dumps(fail))
