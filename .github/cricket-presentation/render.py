from pathlib import Path
import urllib.request,json,zipfile,subprocess,tempfile,re,textwrap
import pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from pbixray import PBIXRay
root=Path.cwd();out=root/'assets/project-presentations';out.mkdir(parents=True,exist_ok=True);work=Path(tempfile.mkdtemp());source='https://raw.githubusercontent.com/Ishmael366/PowerBI/main/Projects/Cricket.pbix';file=work/'Cricket.pbix';urllib.request.urlretrieve(source,file);model=PBIXRay(str(file));tables=[]
for name in model.tables:
 try:
  frame=model.get_table(str(name))
  if len(frame)>0:tables.append((str(name),frame))
 except Exception:pass
if not tables:raise RuntimeError('No original report data could be decoded')
def score(item):
 name,frame=item;hits=sum(bool(re.search(r'run|wicket|bat|bowl|strike|player|oppos|inning',str(c),re.I)) for c in frame.columns);return hits*1000000+min(len(frame),999999)
name,df=max(tables,key=score);columns=[str(c) for c in df.columns];numeric=[]
for column in df.columns:
 values=pd.to_numeric(df[column].astype(str).str.replace('*','',regex=False),errors='coerce')
 if values.notna().sum()>max(3,len(df)*.6):numeric.append((str(column),values))
metric=next(((c,s) for c,s in numeric if re.search(r'^(runs|runs scored|wickets)$',c,re.I)),next(((c,s) for c,s in numeric if re.search(r'run|wicket|strike|average|score',c,re.I)),numeric[0] if numeric else None));category=next((c for c in df.columns if re.search(r'player|oppos|team|ground|country|name',str(c),re.I) and 1<df[c].nunique()<120),next((c for c in df.columns if df[c].dtype=='object' and 1<df[c].nunique()<80),None));layout={}
try:
 with zipfile.ZipFile(file) as z:
  layout=json.loads(z.read('Report/Layout').decode('utf-16-le'))
except Exception:pass
pages=[s.get('displayName',s.get('name','Page')) for s in layout.get('sections',[])];visuals=sum(len(s.get('visualContainers',[])) for s in layout.get('sections',[]));bg='#101610';ink='#edf2e8';muted='#b5c5b4';green='#b4d69e';plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':muted,'xtick.color':muted,'ytick.color':ink,'axes.edgecolor':'#41503e','axes.facecolor':bg,'figure.facecolor':bg,'font.size':18});slides=[]
def base(title,subtitle):
 fig=plt.figure(figsize=(19.2,10.8),dpi=100);fig.text(.06,.92,'CRICKET',fontsize=15,color=green,weight='bold');fig.text(.06,.855,title,fontsize=34,weight='bold');fig.text(.06,.805,subtitle,fontsize=18,color=muted);fig.text(.06,.04,'Report data presentation · original Power BI model',fontsize=13,color=muted);return fig
def save(fig,index):
 path=work/('slide-'+str(index)+'.png');fig.savefig(path,dpi=100);plt.close(fig);slides.append(path)
fig=base('A view into the report','The presentation uses the data stored in the project’s original report file.')
for x,value,label in [(.07,f'{len(df):,}',f'Rows in {name}'),(.40,str(len(tables)),'Tables with stored data'),(.70,str(len(columns)),'Fields in the main table')]:fig.text(x,.57,value,fontsize=66,weight='bold',color=green);fig.text(x,.49,textwrap.fill(label,27),fontsize=20,color=muted)
fig.text(.07,.25,'Main table: '+name,fontsize=24);fig.text(.07,.17,'Fields: '+', '.join(columns[:6]),fontsize=18,color=muted,wrap=True);save(fig,0)
if category:
 if metric:
  c,values=metric;temp=pd.DataFrame({'category':df[category].astype(str),'value':values});mean=bool(re.search(r'rate|average|percent|\bavg\b',c,re.I));series=temp.groupby('category')['value'].mean() if mean else temp.groupby('category')['value'].sum();label=('Mean ' if mean else 'Total ')+c
 else:series=df.groupby(category).size();label='Records'
 series=series.sort_values().tail(10);fig=base(label+' by '+str(category),'Comparison across the categories present in the original report model.');ax=fig.add_axes([.25,.15,.66,.56]);bars=ax.barh(range(len(series)),series.values,color=green);ax.set_yticks(range(len(series)),[textwrap.fill(str(v),22) for v in series.index],fontsize=16);ax.set_xlim(left=0,right=max(series.max()*1.18,1));ax.set_xlabel(label,fontsize=16);ax.spines[['top','right','left']].set_visible(False);ax.grid(axis='x',alpha=.12);ax.set_axisbelow(True)
 for bar,value in zip(bars,series.values):ax.text(bar.get_width()+series.max()*.015,bar.get_y()+bar.get_height()/2,f'{value:,.1f}'.rstrip('0').rstrip('.'),va='center',fontsize=15)
 save(fig,1)
if metric:
 c,values=metric;fig=base('Distribution of '+c,'The spread of the stored observations, with each bin showing its record count.');ax=fig.add_axes([.10,.15,.80,.56]);ax.hist(values.dropna(),bins=min(18,max(5,int(np.sqrt(values.notna().sum())))),color=green,edgecolor=bg);ax.set_xlabel(c);ax.set_ylabel('Records');ax.set_ylim(bottom=0);ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.12);ax.set_axisbelow(True);save(fig,2)
fig=base('Report structure','The data model and report layout describe the build behind the presentation.');details=[('Model table',name),('Report pages',str(len(pages))),('Visual containers',str(visuals)),('Included fields',', '.join(columns[:8]))]
for i,(label,value) in enumerate(details):
 y=.67-i*.12;fig.text(.08,y,label.upper(),fontsize=14,color=green,weight='bold');fig.text(.33,y,textwrap.fill(value,63),fontsize=22,color=ink)
save(fig,3);listing=work/'slides.txt';listing.write_text(''.join("file '"+str(p)+"'\nduration 6\n" for p in slides)+"file '"+str(slides[-1])+"'\n");dest=out/'project-cricket-data-presentation.mp4';subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(listing),'-t',str(len(slides)*6),'-r','30','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(dest)],check=True);sheet=Image.new('RGB',(960,540),'#101610')
for i,p in enumerate(slides):im=Image.open(p);im.thumbnail((480,270));sheet.paste(im,((i%2)*480,(i//2)*270))
sheet.save(out/'cricket-report-review.jpg',quality=92);result={'kind':'Report data presentation','src':'assets/project-presentations/'+dest.name,'source':source,'width':1920,'height':1080,'audio':False,'source_table':name,'source_rows':len(df),'source_fields':columns,'source_tables':len(tables),'report_pages':pages,'report_visuals':visuals,'metric':metric[0] if metric else None,'category':str(category) if category is not None else None};(out/'cricket-report-presentation.json').write_text(json.dumps(result,indent=2));print('Rendered report using original data:',name,len(df),'rows')
