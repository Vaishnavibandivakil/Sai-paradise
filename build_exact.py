# coding: utf-8
from pathlib import Path
import json,re,html as H
original=Path('source/terminal-original.html').read_text()
data=json.loads(Path('source/terminal-data.json').read_text())
changes={22:'EXPLORE MACHINES',35:'REQUEST QUOTE',83:'The next connection starts today.',123:'Copyright Sai Paradise Machine Tools (India) Pvt. Ltd. All Rights Reserved',127:'Machines',138:'Why Sai Paradise',141:'Why Sai Paradise?',154:'Established in 1991, Sai Paradise Machine Tools develops equipment for wire harness processing in Hyderabad, India.',1463:'We build the future of manufacturing through every connection.',1471:'Precision machinery that takes your wires from the first cut to the final test... ',1478:'in one connected production process. ',1493:'Powering the connections behind the industries you know',1638:'EXPLORE MACHINES',1639:'01 WIRE PREPARATION',1640:'Get the First Step Right',1648:'Cut and strip wires with equipment selected for your application. Begin with the preparation process your production line needs.',1659:'LEARN MORE',1660:'02 HARNESS ASSEMBLY',1661:'Make Every Connection Count',1668:'Twisting, crimping and taping equipment for the next stage of your manufacturing process. Explore machine options for your workflow.',1680:'COMPLETE YOUR PROCESS',1681:'03 QUALITY & TESTING',1682:'Complete the Production Process',1689:'Check assembled wire harnesses with dedicated continuity testing equipment. Bring the final step into your production workflow.',1691:'Start with one process. Build on your timetable.',939:'The workflow',1710:'From the first wire to the final connection.',1732:'Discuss your wire sizes, materials and production requirements with the Sai Paradise team.',1736:'Your email application will open with your requirements ready to send.',1756:'Sai Paradise Machine Tools develops equipment for wire harness processing, from cutting and stripping to twisting, crimping, taping and testing. Explore the equipment behind each connection:',1765:'Introducing Sai Paradise Wire Processing Machines',1776:'Prepare wires for the next stage of production.',1784:'Prepare Every Wire',1790:'Cutting and stripping equipment helps prepare wires and sleeves for the steps that follow. Choose the machine for your application.',1810:'Start with the equipment your process needs today. Explore more machine options as your production requirements grow.',1817:'Equipment selected for the work your line needs to do.',1824:'Connect Your Workflow',1830:'Twisting, crimping and taping machinery supports wire harness preparation and assembly across your production process.',1837:'Bring the final step into your process.',1850:'Dedicated harness continuity testers help you check assembled harnesses at the final stage of your workflow.',1861:'Build your wire processing workflow one machine at a time. From the first cut to the final test, start with the equipment you need and explore additional machines as your production grows.',1875:'One Connected Process',1892:'Built for Industry',1899:'Built in Hyderabad for the people making every connection count',1930:'Sai Paradise',1931:'Machine Tools',1936:'Precision starts with the details. From the first wire to the finished harness, the right equipment supports every connection.',1937:'Established 1991',1957:'Tell us about your application, materials and production needs. We’ll help you explore machine options for your wire processing workflow:',1971:'Machine selection',1981:'Application requirements',1991:'Production workflow',2001:'Wire processing, from start to finish.',2060:'Discuss your machine requirements',2063:'Discuss machine options',2065:'Discuss machine options',2067:'Discuss your application',2070:'Explore your wire processing workflow',2083:'Contact us and let’s discuss ',2090:'your next connection',2484:'Here are the most common questions about Sai Paradise machines and wire processing.',2489:'Sai Paradise Machine Tools | Wire Processing Machines',2490:'Wire harness processing equipment by Sai Paradise Machine Tools, Hyderabad. Cutting, stripping, twisting, crimping, taping and testing. Established 1991.',2642:'CUT & STRIP',2649:'Prepare for a Better Connection',2656:'Cutting and stripping machines prepare wires and sleeves for harness production. Explore equipment options suited to the dimensions and materials in your application.',2668:'TWIST & ASSEMBLE',2675:'Wire Ends Ready for Assembly',2682:'Prepare wire ends with dedicated twisting equipment. Explore Sai Paradise machines for the connection work your production line needs.',2693:'CRIMP & TAPE',2700:'Build the Harness, Step by Step',2707:'Sai Paradise',2717:' offers crimping and taping equipment for harness assembly. Discuss your terminals, wire sizes and application requirements with our team.',2730:'TEST & COMPLETE',2737:'Confidence at the Final Step',2744:'Check assembled harnesses with dedicated continuity testing equipment. Complete your wire processing workflow with a machine selected for the task.'}
# Preserve the FAQ layout and category interactions while replacing product claims.
faqs=[('What machines does Sai Paradise offer?','Our range includes equipment for wire cutting, sleeve cutting, stripping, twisting, crimping, harness taping and continuity testing.'),('How do I choose a machine?','Share your material, wire sizes, process requirements and production needs with our team. We can discuss suitable machine options.'),('What is wire harness processing?','It is the sequence of preparing, assembling and testing wires and connections used in an electrical harness.'),('Can I discuss my application?','Yes. Tell us about your wire types, required process and the work your production line needs to perform.'),('Which industries do you serve?','Applications include automotive, aerospace, railways, appliances, electrical and electronics, and mining and explosives.'),('How can I request pricing?','Contact info@saiparadise.com with the machine or process you need and your application details.'),('What information helps with a quote?','Include your wire sizes, material, required process, production needs and any relevant application details.'),('Can I start with one machine?','Discuss the first process you want to equip. Our range covers several stages of wire harness processing.'),('Where is Sai Paradise based?','Sai Paradise Machine Tools (India) Pvt. Ltd. is based in Hyderabad, India.'),('Who is Sai Paradise?','Sai Paradise develops machines and equipment for wire harness processing.'),('When was the company established?','Sai Paradise was established in 1991.'),('How do I discuss delivery?','Contact our team to discuss the machine, availability and delivery details for your requirement.'),('How do I assess machine fit?','Share details of your current workflow and application. Machine suitability depends on the specific task and materials.'),('What should I share about my materials?','Tell us about wire and sleeve dimensions, material types, terminals and the process you need to perform.'),('Can I explore several process stages?','Yes. Our range covers cutting, stripping, twisting, crimping, taping and testing.'),('How do I reach the team?','Email info@saiparadise.com or call +91 72870 00222.'),('What details are needed for an enquiry?','Provide your contact details, machine or process of interest, and application requirements.'),('How is equipment selected?','Machine selection starts with the operation, material and production needs of your application.'),('Can we discuss an existing workflow?','Yes. Describe your current process and the step you want to equip.'),('How do I ask about setup?','Contact the team with your selected machine and application to discuss installation and setup requirements.'),('What support is available?','Ask our team about support and training for the specific machine you are considering.'),('How do I ask about maintenance?','Contact Sai Paradise for machine-specific operation and maintenance information.')]
qidx=[2139,2176,2201,2214,2227,2245,2258,2271,2284,2297,2310,2327,2340,2353,2366,2379,2392,2409,2422,2435,2448,2461]
aidx=[2146,2183,2208,2221,2234,2252,2265,2278,2291,2304,2317,2334,2347,2360,2373,2386,2399,2416,2429,2442,2455,2468]
for (q,a),qi,ai in zip(faqs,qidx,aidx):changes[qi]=q;changes[ai]=a
for i in [2169,2195]:changes[i]=''
changes.update({470:'Industries',806:'Applications',1011:'Support',1340:'Make your next connection',1357:'Ready for your next machine?',1804:'Build the Process You Need',1844:'Complete Your Workflow'})
changes.update({int(k):v for k,v in json.loads(Path('source/menu-content.json').read_text()).items()})
data[2144]=[2145]
data[2181]=[2182]
# Apply strings to both rendered markup and the original hydration payload.
page=original
for i,new in sorted(changes.items(),key=lambda item:-len(str(data[item[0]]))):
 old=data[i]
 if not isinstance(old,str):continue
 page=page.replace(H.escape(old,quote=True),H.escape(new,quote=True)).replace(H.escape(old,quote=True).replace('&#x27;','&#39;'),H.escape(new,quote=True)).replace(H.escape(old,quote=False),H.escape(new,quote=False)).replace(old,new)
 data[i]=new
# Replace other readable menu/footer text, without changing component identifiers or route keys.
for i,v in enumerate(data):
 if not isinstance(v,str) or v.startswith(('http','/')):continue
 if ' ' in v and not re.search(r'[_{}<>]',v):
  nv=v.replace('Terminal Industries','Sai Paradise Machine Tools').replace('Terminal','Sai Paradise').replace('Yard Operating System','Wire Processing Range').replace('Yard Management','Wire Processing').replace('Yard Efficiency','Production Planning')
  if nv!=v:page=page.replace(H.escape(v,quote=False),H.escape(nv,quote=False));data[i]=nv
# Colors are also present in CMS data and shaders.
colors={'#abff02':'#ff1400','#ABFF02':'#ff1400','#052424':'#303849','#fb6b3c':'#ff1400','#454742':'#2f3e47','#f0f0f0':'#f7f8f8','171,255,2':'255,20,0','5,36,36':'48,56,73'}
for i,v in enumerate(data):
 if isinstance(v,str):
  for a,b in colors.items():v=v.replace(a,b)
  data[i]=v
for a,b in colors.items():page=page.replace(a,b)
# Keep asset URLs local. Vue's image component leaves local filenames untransformed.
media=json.loads(Path('source/media-map.json').read_text()) if Path('source/media-map.json').exists() else {}
# Industry wordmarks replace third-party customer and investor logos.
logoids=[i for i,v in enumerate(data) if isinstance(v,str) and v.startswith('https://a.storyblok.com/') and (v.endswith('.svg') or 'logo-stripe' in v)]
labels=['Automotive','Aerospace','Railways','Appliances','Electronics','Mining & Explosives']
for j,i in enumerate(logoids):
 path=f'/sai-industry-{j%6}.svg';label=labels[j%6]
 Path('dist'+path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="260" height="85" viewBox="0 0 260 85"><text x="130" y="49" text-anchor="middle" fill="#303849" font-family="Arial,sans-serif" font-size="23" font-weight="600">{H.escape(label)}</text></svg>')
 media[data[i]]=path
# Product imagery and videos carry Sai Paradise content. The two 3D sequences remain original.
for i,path in {1632:'/sai-assets/images/gallery/01-1.jpg',1653:'/sai-assets/images/gallery/c1-1.jpg',1674:'/sai-assets/images/gallery/h1-1.jpg',1934:'/sai-assets/images/slide03.jpg',2723:'/sai-assets/images/gallery/h1-1.jpg'}.items():media[data[i]]=path
for i,v in enumerate(data):
 if isinstance(v,str) and v.startswith('https://a.storyblok.com/') and v.endswith('.mp4') and 'dummy-' not in v:media[v]='/sai-assets/images/video2.mp4'
for u,path in sorted(media.items(),key=lambda kv:-len(kv[0])):
 page=re.sub(re.escape(u)+r'(?:/m/[^"\s<>]*)?',lambda m:path,page)
for i,v in enumerate(data):
 if isinstance(v,str) and v in media:data[i]=media[v]
page=re.sub(r'(<script[^>]+id="__NUXT_DATA__"[^>]*>).*?(</script>)',lambda m:m[1]+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+m[2],page,flags=re.S)
# Remove external tracking; keep Nuxt and its original interaction code.
page=re.sub(r'<script[^>]+src="https://t.contentsquare.net/[^>]*></script>','',page)
page=re.sub(r'<script>function initApollo\(\).*?</script>','',page,flags=re.S)
page=page.replace('IS_PRODUCTION:true','IS_PRODUCTION:false').replace('gtag:{enabled:true','gtag:{enabled:false')
page=re.sub(r'<script type="application/ld\+json".*?</script>','',page,flags=re.S)
page=re.sub(r'<link[^>]+(?:googletagmanager|contentsquare)[^>]*>','',page)
page=re.sub(r'<link rel="canonical"[^>]*>','',page)
page=page.replace('</head>','<link rel="stylesheet" href="/sai-exact.css"><link rel="stylesheet" href="/sai-identity.css"><link rel="stylesheet" href="/sai-blend.css"></head>').replace('</body>','<script src="/sai-exact.js" defer></script><script src="/sai-blend.js" defer></script></body>')
Path('dist/index.html').write_text(page)
Path('dist/promo/index.html').write_text('<!doctype html><html><head><meta http-equiv="refresh" content="0;url=/"><title>Sai Paradise</title></head><body><a href="/">Open Sai Paradise</a></body></html>')
# Recolor original CSS and any animation constants, retaining all timelines and geometry.
for path in Path('source/terminal-cache').rglob('*'):
 if path.suffix not in ['.css','.js']:continue
 t=path.read_text()
 for a,b in colors.items():t=t.replace(a,b)
 if Path('source/runway-media.json').exists():
  t=t.replace('/static/frames/home/desktop/webp/hero_anim_desktop_60_{index}.webp','/static/frames/sai-runway/desktop/frame_{index}.jpg').replace('/static/frames/home/mobile/webp/hero_anim_mobile_60_{index}.webp','/static/frames/sai-runway/mobile/frame_{index}.jpg').replace('/static/frames/solutions/webp/{index}.webp','/static/frames/sai-runway/features/frame_{index}.jpg')
 t=t.replace('googleTagManager:MC({id:"GTM-KWFT3XRZ"})','googleTagManager:{}')
 out=Path('dist')/path.relative_to('source/terminal-cache');out.write_text(t)
print('Exact layout generated; hydration content updated; original scroll timelines retained.')
