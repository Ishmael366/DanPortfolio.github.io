import asyncio,json,time,subprocess,tempfile,os,re,hashlib
from pathlib import Path
from PIL import Image,ImageChops,ImageStat,ImageDraw
from playwright.async_api import async_playwright
ROOT=Path.cwd();OUT=ROOT/'assets/project-presentations';OUT.mkdir(parents=True,exist_ok=True);WORK=Path(tempfile.mkdtemp(prefix='game-footage-'));TASKS=json.loads((ROOT/'.github/portfolio-footage/tasks.json').read_text());results={};reviews=[]
async def click_start(page,box,title):
 for selector in ['#startButton','button#start-button']:
  loc=page.locator(selector)
  if await loc.count() and await loc.first.is_visible():
   try:await loc.first.click(timeout=2000)
   except Exception:pass
 for label in ['Start Game','Play','Start','New Game','Begin']:
  loc=page.get_by_role('button',name=label,exact=True)
  if await loc.count() and await loc.first.is_visible():
   try:await loc.first.click(timeout=2000);break
   except Exception:pass
 if 'Tower Defense' in title or title=='Retro Fortress':
  for attempt in range(2):
   image=WORK/('menu-'+re.sub('[^a-z]','',title.lower())+str(attempt)+'.png');await page.screenshot(path=str(image));p=subprocess.run(['tesseract',str(image),'stdout','tsv'],capture_output=True,text=True);words=[]
   for line in p.stdout.splitlines()[1:]:
    cols=line.split('\t')
    if len(cols)>=12 and cols[11].strip().lower() in ['play','start'] and float(cols[10])>30:words.append(cols)
   if words:
    c=words[0];await page.mouse.click(int(c[6])+int(c[8])/2,int(c[7])+int(c[9])/2,delay=200);await asyncio.sleep(1.5)
    if 'Tower Defense' in title:await page.mouse.click(box['x']+box['width']*.22,box['y']+box['height']*.46,delay=200)
    break
async def interact(page,t,i,box):
 await page.bring_to_front();k=t['id'];title=t['title']
 if 'calculator' in k:
  labels=['7','+','3','=','AC','8','×','2','='];label=labels[i%len(labels)];loc=page.get_by_role('button',name=label,exact=True)
  if await loc.count():await loc.first.click(timeout=1000)
 elif 'connect-four' in k:
  loc=page.locator('.grid > div').nth(35+i%7)
  if await loc.count():await loc.click(timeout=1000)
 elif 'battleships' in k:
  loc=page.locator('.grid-computer > div').nth((i*13)%100)
  if await loc.count():await loc.click(timeout=1000)
 elif 'minesweeper' in k:
  cells=page.locator('.tk-button,.cell,.square,.grid button,#grid button,[data-row][data-col]')
  if await cells.count():await cells.nth(min(i*3,await cells.count()-1)).click(timeout=1000)
 elif 'cpp-course' in k:
  selects=page.locator('select')
  if await selects.count():
   options=await selects.first.locator('option').evaluate_all('(els)=>els.map(e=>e.value)')
   if options:await selects.first.select_option(options[min(i,len(options)-1)])
  await page.mouse.wheel(0,180 if i%2==0 else -90)
 elif 'moba' in k:
  await page.mouse.click(box['x']+box['width']*(.32+.15*(i%3)),box['y']+box['height']*(.35+.15*(i%2)),button='right');await page.keyboard.press('q')
 else:
  key=['ArrowRight','ArrowUp','ArrowLeft','ArrowDown'][i%4] if not t.get('native') else ['w','d','Space','a'][i%4]
  if 'space-invaders' in k:
   await page.keyboard.press('Space');key='a' if i%2 else 'd'
  if t['id']=='project-unity-3d-c86e65c87f':
   if i==0:await page.keyboard.press('Space')
   await page.keyboard.press('ArrowLeft' if i%2 else 'ArrowRight');await page.mouse.down();await asyncio.sleep(.3);await page.mouse.up()
  else:await page.keyboard.down(key);await asyncio.sleep(.35);await page.keyboard.up(key)
  if t.get('native') and i%3==0:await page.mouse.down();await asyncio.sleep(.15);await page.mouse.up()
async def capture(browser,t):
 ident=t['id'];folder=WORK/ident;folder.mkdir();ctx=None
 try:
  ctx=await browser.new_context(viewport={'width':1920,'height':1080},record_video_dir=str(folder),record_video_size={'width':1920,'height':1080},accept_downloads=False);page=await ctx.new_page();t0=time.monotonic();await page.goto(t['url'],wait_until='domcontentloaded',timeout=90000);await page.add_style_tag(content='aside,body>footer{visibility:hidden!important}')
  await asyncio.sleep(3)
  if t['id']=='project-unity-3d-c86e65c87f':
   await page.get_by_role('button',name='Play demo',exact=True).click()
  if 'minesweeper' in t['id']:await page.locator('.tk-button').first.wait_for(timeout=60000)
  if t.get('native'):
   await page.wait_for_function('''()=>{const c=[...document.querySelectorAll('canvas')].find(c=>c.width>200&&c.getBoundingClientRect().width>100);if(!c)return false;return ![...document.querySelectorAll('#unity-loading-bar,#loading-bar,.loading-bar,#loading,.loading')].some(e=>getComputedStyle(e).display!=='none'&&getComputedStyle(e).visibility!=='hidden'&&e.getBoundingClientRect().height>10)}''',timeout=100000);await asyncio.sleep(15)
  target=await page.evaluate('''()=>{const candidates=[...document.querySelectorAll('canvas,#grid,.grid,#game,.game-container,.game-board,.board,#root,main,.battleship-grid')].filter(e=>{const r=e.getBoundingClientRect();return r.width>80&&r.height>80&&getComputedStyle(e).visibility!=='hidden'});const e=candidates.find(e=>e.tagName==='CANVAS')||candidates[0]||document.body;const r=e.getBoundingClientRect();return {x:Math.max(0,r.x),y:Math.max(0,r.y),width:Math.min(r.width,1920-Math.max(0,r.x)),height:Math.min(r.height,1080-Math.max(0,r.y)),canvas:e.tagName==='CANVAS'}}''');box=target
  if 'battleships' in ident:
   await page.evaluate('''()=>{const ships=[...document.querySelectorAll('.ship')];for(let i=0;i<ships.length;i++){const s=ships[i];s.firstElementChild.dispatchEvent(new MouseEvent('mousedown',{bubbles:true}));s.dispatchEvent(new DragEvent('dragstart',{bubbles:true}));document.querySelectorAll('.grid-user>div')[i*10].dispatchEvent(new DragEvent('drop',{bubbles:true}));}document.querySelector('#start')?.click()}''');box={'x':0,'y':0,'width':1920,'height':900}
  await click_start(page,box,t['title']);await asyncio.sleep(2)
  if t.get('native'):
   try:await page.mouse.click(box['x']+box['width']*.5,box['y']+box['height']*.45,delay=150)
   except Exception:pass
  start=time.monotonic()-t0;shots=[]
  for i in range(10):
   try:await interact(page,t,i,box)
   except Exception:pass
   await asyncio.sleep(.7)
   if i in [0,4,9]:
    shot=folder/('frame-'+str(i)+'.png');await page.screenshot(path=str(shot));shots.append(shot)
  end=time.monotonic()-t0;video=page.video;await ctx.close();ctx=None;raw=await video.path();name=ident+'-cloud-game.mp4';dest=OUT/name;x=max(0,int(box['x'])//2*2);y=max(0,int(box['y'])//2*2);width=max(2,int(box['width'])//2*2);height=max(2,int(box['height'])//2*2)
  subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-i',str(raw),'-t',str(end-start),'-vf',f'crop={width}:{height}:{x}:{y}','-an','-c:v','libx264','-threads','1','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(dest)],check=True)
  checks=[Image.open(f).convert('RGB').crop((x,y,x+width,y+height)).resize((192,108)) for f in shots];variation=max([sum(ImageStat.Stat(ImageChops.difference(checks[0],im)).mean)/3 for im in checks[1:]] or [0])
  results[ident]={'status':'captured','src':'assets/project-presentations/'+name,'width':width,'height':height,'seconds':round(end-start,1),'variation':round(variation,3),'kind':'Actual published project recording','audio':False,'source':t['url']};reviews.append((t['title'],checks[-1]));print('CAPTURED',ident,width,height,flush=True)
 except Exception as exc:results[ident]={'status':'failed','reason':str(exc)[:220]};print('FAILED',ident,str(exc)[:150],flush=True)
 finally:
  if ctx:
   try:await ctx.close()
   except Exception:pass
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(headless=True,args=['--mute-audio','--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader']);sem=asyncio.Semaphore(1)
  async def limited(t):
   async with sem:await capture(browser,t)
  await asyncio.gather(*(limited(t) for t in TASKS));await browser.close()
asyncio.run(main());(OUT/'cloud-capture-results.json').write_text(json.dumps(results,indent=2));sheet=Image.new('RGB',(1000,150*max(1,(len(reviews)+3)//4)),'#111711');draw=ImageDraw.Draw(sheet)
for i,(title,im) in enumerate(reviews):
 im=im.resize((240,135));x=i%4*250;y=i//4*150;sheet.paste(im,(x,y));draw.text((x+3,y+135),title[:34],fill='white')
sheet.save(OUT/'cloud-capture-review.jpg',quality=91)
