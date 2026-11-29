from pathlib import Path
import json,subprocess,re,time,math
from PIL import Image,ImageDraw
import yt_dlp
ROOT=Path.cwd();out=ROOT/'assets/project-presentations';out.mkdir(parents=True,exist_ok=True);tasks=json.loads((ROOT/'.github/source-footage/tasks.json').read_text());results={};groups={}
for task in tasks:groups.setdefault(task['video'],[]).append(task)
reviews=[]
for video,items in groups.items():
 try:
  with yt_dlp.YoutubeDL({'quiet':True,'no_warnings':True,'skip_download':True,'noplaylist':True,'retries':0,'extractor_retries':0,'socket_timeout':35,'js_runtimes':{'node':{}}}) as y:info=y.extract_info('https://www.youtube.com/watch?v='+video,download=False)
  formats=[f for f in info.get('formats',[]) if f.get('vcodec') not in [None,'none'] and f.get('height',0)>=720 and f.get('height',0)<=2160 and f.get('protocol')=='https']
  if not formats:raise RuntimeError('No public direct video format available')
  fmt=max(formats,key=lambda f:(f.get('height',0),f.get('vcodec','').startswith('avc1')))
 except Exception as exc:
  for task in items:results[task['id']]={'status':'unavailable','reason':str(exc)[:180]}
  print('SOURCE UNAVAILABLE',video,str(exc)[:100],flush=True);continue
 for task in items:
  ident=task['id']
  try:
   chosen='verified scene timestamp'
   if task.get('start') is not None:start=task['start']
   else:
    chapters=[c for c in info.get('chapters',[]) if re.search(r'game.?play|play.?test|testing the game|game demo|final result|finished game|game preview|showcase',c.get('title',''),re.I)]
    if chapters:chapter=chapters[-1];start=chapter['start_time']+min(8,max(0,(chapter.get('end_time',chapter['start_time']+20)-chapter['start_time'])/4));chosen=chapter['title']
    else:start=max(0,info.get('duration',0)-150);chosen='late project demonstration candidate'
   width=fmt['width'];height=fmt['height'];crop=task.get('crop')
   if crop:x,y,cw,ch=[int(v*width/1280)//2*2 for v in crop]
   else:x,y,cw,ch=int(width*.04)//2*2,int(height*.14)//2*2,int(width*.76)//2*2,int(height*.72)//2*2
   dest=out/(ident+'-source-excerpt.mp4');cmd=['ffmpeg','-v','error','-nostdin','-y','-ss',str(start),'-i',fmt['url'],'-t','12','-vf',f'crop={cw}:{ch}:{x}:{y}','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(dest)];r=subprocess.run(cmd,capture_output=True,timeout=180)
   if r.returncode:raise RuntimeError('Public video segment could not be read')
   frames=[]
   for second in [2,6,10]:
    image=out/(ident+'-candidate-'+str(second)+'.jpg');subprocess.run(['ffmpeg','-v','error','-y','-ss',str(second),'-i',str(dest),'-frames:v','1',str(image)],capture_output=True,check=True);im=Image.open(image).convert('RGB');im.thumbnail((300,170));frames.append(im);image.unlink()
   results[ident]={'status':'candidate','src':'assets/project-presentations/'+dest.name,'source':'https://www.youtube.com/watch?v='+video,'source_start_seconds':round(start,2),'chapter':chosen,'width':cw,'height':ch,'kind':'Source tutorial excerpt','audio':False,'requires_visual_review':True};reviews.append((task['title'],frames));print('SOURCE CANDIDATE',ident,flush=True)
  except Exception as exc:results[ident]={'status':'unavailable','reason':str(exc)[:160]};print('CLIP UNAVAILABLE',ident,str(exc)[:120],flush=True)
 time.sleep(2)
(out/'source-footage-results.json').write_text(json.dumps(results,indent=2))
for part in range(math.ceil(len(reviews)/6)):
 batch=reviews[part*6:(part+1)*6];sheet=Image.new('RGB',(930,205*len(batch)),'#111711');draw=ImageDraw.Draw(sheet)
 for row,(title,frames) in enumerate(batch):
  for column,im in enumerate(frames):sheet.paste(im,(column*310,row*205))
  draw.text((4,row*205+173),title,fill='white')
 sheet.save(out/('source-footage-review-'+str(part+1)+'.jpg'),quality=90)
print('Source clips prepared for visual review',len(reviews),flush=True)
