from pathlib import Path
import io,json,urllib.request,zipfile,re
root=Path.cwd();tasks=json.loads((root/'.github/editor-source-audit/tasks.json').read_text());results=[]
for t in tasks:
 out={'id':t['id'],'title':t['title'],'source':t['urls'][0],'editor_build_tested':False}
 try:
  with urllib.request.urlopen(t['urls'][0],timeout=180)as r:data=r.read()
  with zipfile.ZipFile(io.BytesIO(data))as z:
   names=z.namelist();versions=[n for n in names if n.endswith('ProjectSettings/ProjectVersion.txt')];out['unity_projects']=[]
   for p in versions:
    base=p[:-len('ProjectSettings/ProjectVersion.txt')];text=z.read(p).decode(errors='replace');match=re.search(r'm_EditorVersion:\s*(\S+)',text);scenes=[n for n in names if n.startswith(base+'Assets/')and n.endswith('.unity')];out['unity_projects'].append({'root':base,'editor_version':match[1]if match else None,'scenes':scenes,'script_count':sum(n.startswith(base+'Assets/')and n.endswith('.cs')for n in names),'packages_manifest':base+'Packages/manifest.json'in names})
   out['source_files']=len(names);out['bytes']=len(data);out['status']='unity_project_present'if any(p['scenes']for p in out['unity_projects'])else'no_complete_unity_project'
 except Exception as exc:out.update(status='unavailable',reason=type(exc).__name__)
 results.append(out);print(t['title'],out['status'],flush=True)
p=root/'assets/project-presentations';p.mkdir(parents=True,exist_ok=True);(p/'pending-editor-source-audit.json').write_text(json.dumps(results,indent=2))
