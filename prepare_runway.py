from pathlib import Path
import subprocess,json,re
movie=Path('dist/sai-assets/sai-machinery-hero.mp4')
if not movie.exists():raise SystemExit('Runway video has not been downloaded yet.')
info=subprocess.run(['/usr/local/bin/ffmpeg','-i',str(movie)],capture_output=True,text=True).stderr
m=re.search(r'Duration: (\d+):(\d+):([\d.]+)',info)
duration=int(m[1])*3600+int(m[2])*60+float(m[3])
def extract(folder,count,vf,offset=0,span=None):
 dest=Path('dist/static/frames/sai-runway')/folder;dest.mkdir(parents=True,exist_ok=True)
 length=span or duration
 cmd=['/usr/local/bin/ffmpeg','-y','-loglevel','error','-ss',str(offset),'-i',str(movie),'-vf',f'fps={count/length},'+vf,'-frames:v',str(count),'-start_number','0','-q:v','3',str(dest/'frame_%d.jpg')]
 subprocess.run(cmd,check=True)
 files=list(dest.glob('frame_*.jpg'))
 if len(files)<count:
  last=dest/f'frame_{len(files)-1}.jpg'
  for i in range(len(files),count):(dest/f'frame_{i}.jpg').write_bytes(last.read_bytes())
 assert all((dest/f'frame_{i}.jpg').exists() for i in range(count))
 print(folder,count,'frames',flush=True)
extract('desktop',410,'scale=1600:900:force_original_aspect_ratio=increase,crop=1600:900')
extract('mobile',409,'scale=1926:1076,crop=900:1076,scale=720:860,pad=720:1560:0:350,fillborders=top=350:bottom=350:mode=smear')
extract('features',272,'scale=1200:675:force_original_aspect_ratio=increase,crop=1200:675')
Path('source/runway-media.json').write_text(json.dumps({'image_task':'0d9dd893-994b-40e2-8293-fa8838ab4417','video_task':'62dee399-755b-49ff-bf9f-363dcb3138a8','duration':duration,'desktop_frames':410,'mobile_frames':409,'feature_frames':272,'video':'/sai-assets/sai-machinery-hero.mp4'},indent=2))
print('Scroll-scrubbing sequences ready.')
