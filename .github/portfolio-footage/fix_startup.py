from pathlib import Path
import json,re,gzip,zlib,struct,urllib.request,urllib.parse,threading,functools,http.server
import UnityPy
from UnityPy.streams import EndianBinaryReader
root=Path.cwd();directory=root/'.github/portfolio-footage/previews';directory.mkdir(exist_ok=True);metadata={}
projects=[('project-unity-3d-c82900d87c','Reflect','unity-demos/unity-3d-c82900d87c/index.html','Assets/01.Scenes/MainScene.unity'),('project-unity-3d-ffc63e840f','Level Worlds','unity-demos/unity-3d-ffc63e840f/index.html','Assets/Scenes/SampleScene.unity'),('project-unity-3d-8c5a6ea19e','Racing Circuit','unity-demos/unity-3d-8c5a6ea19e/index.html','Assets/Scenes/SampleScene.unity')]
PARTS={'project-unity-3d-ffc63e840f':9,'project-unity-3d-8c5a6ea19e':2}
for ident,title,path,scene_path in projects:
 try:
  url='https://ishmael366.github.io/DanPortfolio.github.io/'+path;html=urllib.request.urlopen(url,timeout=60).read().decode();match=re.search(r'dataUrl\s*:\s*([^,\n]+)',html)
  if not match:raise RuntimeError('No compiled build data URL')
  expression=match[1].strip(); literals=re.findall(r'[\"\']([^\"\']+)[\"\']',expression); build=re.search(r'var buildUrl\s*=\s*[\"\']([^\"\']+)',html); value=(build[1]+literals[-1] if expression.startswith('buildUrl') and build else literals[-1]); original_url=urllib.parse.urljoin(url,value);original=(b''.join(urllib.request.urlopen(original_url+'.part'+str(i),timeout=180).read() for i in range(PARTS[ident])) if ident in PARTS else urllib.request.urlopen(original_url,timeout=180).read());raw=gzip.decompress(original) if original[:2]==b'\x1f\x8b' else original;env=UnityPy.load(raw);web=next(iter(env.files.values()));bundle=web.files['data.unity3d'];settings_obj=next(obj for obj in env.objects if obj.type.name=='BuildSettings');settings=settings_obj.read_typetree();scenes=settings['scenes'];target=next((i for i,s in enumerate(scenes) if s==scene_path),None)
  if target is None:raise RuntimeError('The actual project scene is absent from the compiled build')
  old=scenes[0];scenes[0],scenes[target]=scenes[target],scenes[0];settings_obj.save_typetree(settings);changed_files={settings_obj.assets_file}
  if ident=='project-unity-3d-c82900d87c':
   for obj in env.objects:
    if obj.type.name!='MeshRenderer':continue
    try:
     material=obj.read();owner=material.m_GameObject.deref_parse_as_object()
     if owner.m_Name=='Player':
      data=obj.read_typetree();data['m_Enabled']=False;obj.save_typetree(data);changed_files.add(obj.assets_file)
    except Exception:pass
  for name,file in list(bundle.files.items()):
   data=file.save() if file in changed_files else (file.bytes if isinstance(file,EndianBinaryReader) else file.reader.bytes);reader=EndianBinaryReader(data);reader.flags=file.flags;bundle.files[name]=reader
  bundle.files['level0'],bundle.files['level'+str(target)]=bundle.files['level'+str(target)],bundle.files['level0'];web.files['data.unity3d']=EndianBinaryReader(bundle.save(packer='original'));rebuilt=web.save()
  if original[:2]==b'\x1f\x8b':
   flags=original[3];end=10
   if flags&4:size=struct.unpack_from('<H',original,end)[0];end+=2+size
   if flags&8:end=original.index(0,end)+1
   if flags&16:end=original.index(0,end)+1
   if flags&2:end+=2
   compressor=zlib.compressobj(6,zlib.DEFLATED,-15);rebuilt=original[:end]+compressor.compress(rebuilt)+compressor.flush()+struct.pack('<II',zlib.crc32(rebuilt)&0xffffffff,len(rebuilt)&0xffffffff)
  filename=ident+'-startup.data.unityweb';(directory/filename).write_bytes(rebuilt);local='/'+str(directory.relative_to(root))+'/'+filename
  html=html[:match.start(1)]+json.dumps(local)+html[match.end(1):]
  html=re.sub(r'var buildUrl\s*=\s*[\"\']Build[\"\'];','var buildUrl = '+json.dumps(urllib.parse.urljoin(url,'Build'))+';',html)
  # Preserve the original compiled loader/framework/code; only select the actual scene first.
  html=re.sub(r'((?:src|href)=\")([^\"]+)(\")',lambda m:m[1]+(urllib.parse.urljoin(url,m[2]) if not m[2].startswith(('http:','https:','data:','#')) else m[2])+m[3],html)
  (directory/(ident+'.html')).write_text(html);metadata[ident]={'startup_scene':scenes[0],'previous_scene':old,'source':url,'code_recompiled':False,'data_file':filename,'bytes':len(rebuilt),'preview_url':'http://127.0.0.1:8765/'+str(directory.relative_to(root))+'/'+ident+'.html'};print('SCENE FIX',ident,scenes[0],flush=True)
 except Exception as exc:metadata[ident]={'error':str(exc)[:240]};print('SCENE FIX FAILED',ident,str(exc)[:160],flush=True)
(root/'.github/portfolio-footage/startup-results.json').write_text(json.dumps(metadata,indent=2));tasks=json.loads((root/'.github/portfolio-footage/tasks.json').read_text())
for ident,data in metadata.items():
 if data.get('preview_url'):tasks.append({'id':ident,'title':next(t for k,t,_,_ in projects if k==ident),'url':data['preview_url'],'native':True})
(root/'.github/portfolio-footage/tasks.json').write_text(json.dumps(tasks,indent=2))
