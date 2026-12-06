from pathlib import Path
import shutil,os,re,json,csv,hashlib,yaml,subprocess
R=Path.cwd();A=R/'archive/2026-12-06-mp-tomp';A.mkdir(parents=True,exist_ok=True)
exclude={'.git','.agents','.thesis-venv','.workflow-tests','archive'}
files=[p for p in R.rglob('*') if p.is_file() and not any(x in p.relative_to(R).parts for x in exclude)]
inventory={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(A/'before.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2),encoding='utf-8')
(A/'git-before.txt').write_bytes(subprocess.check_output(['git','status','--porcelain=v1','-uall']))
for p in files:
 if p.suffix in ('.md','.yaml','.csv'):
  d=A/'text-before'/p.relative_to(R);d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(p.read_bytes())
M={}
def move(p,to):
 p=R/p;to=R/to
 assert p.resolve().is_relative_to(R) and to.resolve().is_relative_to(R)
 if to.exists():raise FileExistsError(to)
 to.parent.mkdir(parents=True,exist_ok=True);shutil.move(p,to);M[p.as_posix()]=to.as_posix()
for p in list((R/'01-thesis/chapters').glob('*/handoff-v1.1.md')):
 move(p.relative_to(R),'01-thesis/chapters/'+p.parent.name.split('_')[0]+'-'+{'ch02':'theory','ch03':'dynamics','ch04':'vibration','ch05':'electrical','ch06':'robust-learning','ch07':'integration'}[p.parent.name.split('_')[0]]+'.md')
for p in (R/'research/experiment_tasks').glob('*'):
 if p.is_file():move(p.relative_to(R),'01-thesis/research-tasks'+p.suffix)
for p in (R/'research/research_plan').glob('*'):
 if p.is_file():move(p.relative_to(R),'01-thesis/'+p.name)
for p in (R/'research/meeting_notes').glob('*'):
 if p.is_file():move(p.relative_to(R),'archive/2026-12-06-handoff/records/'+p.name)
for p in (R/'presentations').rglob('*'):
 if p.is_file():move(p.relative_to(R),'01-thesis/presentations/'+p.name)
for p in (R/'03-literature/reading_notes').glob('*'):
 if p.is_file():move(p.relative_to(R),'03-literature/'+p.name)
for p in (R/'05-experiments/protocols').glob('*'):
 if p.is_file():move(p.relative_to(R),'05-experiments/'+p.name)
for p in (R/'figures/pdf/atlas').glob('*'):
 if p.is_file():move(p.relative_to(R),'figures/pdf/'+p.name)
for p in (R/'figures/source/pptx').glob('*'):
 if p.is_file():move(p.relative_to(R),'figures/source/'+p.name)
# Rewrite complete Markdown destinations, respecting balanced parentheses.
def rewrite(t,oldbase,newbase):
 matches=list(re.finditer(r'(!?\[[^\]]*\])\(',t))
 for m in reversed(matches):
  i=m.end();n=i;depth=1
  while i<len(t) and depth:
   if t[i]=='(' and t[i-1]!='\\':depth+=1
   if t[i]==')' and t[i-1]!='\\':depth-=1
   i+=1
  raw=t[n:i-1];u=raw.strip('<>').replace('\\','/')
  if re.match(r'^(https?:|mailto:|#|data:)',u):continue
  path,sep,anchor=u.partition('#');old=(oldbase/path).resolve();target=Path(M.get(old.as_posix(),old.as_posix()))
  val=os.path.relpath(target,newbase).replace('\\','/')+(sep+anchor if sep else '')
  t=t[:n]+val+t[i-1:]
 return t
rev={new:old for old,new in M.items()}
for p in list(R.rglob('*.md')):
 rel=p.relative_to(R)
 if any(x in rel.parts for x in ('.git','.agents','.thesis-venv','.workflow-tests')):continue
 # Rewrite moved records, preserve all other historical archives and published snapshots.
 if ('archive' in rel.parts and p.as_posix() not in rev) or 'phd-thesis-workflow-chatgpt-web' in rel.parts:continue
 old=p.read_text(encoding='utf-8-sig');new=rewrite(old,Path(rev.get(p.as_posix(),p.as_posix())).parent,p.parent)
 if new!=old:p.write_text(new,encoding='utf-8',newline='\n')
# Remap CSV cells that store project-relative paths.
for p in (R/'90-sources/material_index.csv',R/'figures/figure_index.csv',R/'03-literature/reference_index.csv',R/'01-thesis/research-tasks.csv'):
 with p.open(encoding='utf-8-sig',newline='') as f:rd=csv.DictReader(f);fields=rd.fieldnames;rows=list(rd)
 for row in rows:
  for k,v in row.items():
   target=M.get((R/v).resolve().as_posix()) if v and len(v)<240 else None
   if target:row[k]=Path(target).relative_to(R).as_posix()
 with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fields);w.writeheader();w.writerows(rows)
for p in [R/'01-thesis/论文思路/博士论文思路.md',R/'motion-planning-home.md',R/'01-thesis/motion-planning-research-framework.md',*list((R/'01-thesis/chapters').glob('*.md')),R/'04-methods/dc-bus-model-and-constraints.md']:
 t=p.read_text(encoding='utf-8-sig');lines=t.splitlines();pos=next(i for i,l in enumerate(lines) if l.startswith('# '));lines[pos+1:pos+1]=['','项目简称 **MP-TOMP**，英文全称 **Multi-Physics Time-Optimal Motion Planning**。中文学位论文题目与既定章节结构保持不变。'];p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
c=R/'config/thesis_config.yaml';d=yaml.safe_load(c.read_text(encoding='utf-8-sig'));d['project_short_name']='MP-TOMP';d['project_full_name']='Multi-Physics Time-Optimal Motion Planning';d['directory_policy']='按需创建目录，不预建空章节或研究方向文件夹';c.write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False),encoding='utf-8')
# Empty directory removal uses rmdir only, with containment and immediate re-checks.
removed=[]
for p in sorted(R.rglob('*'),key=lambda p:len(p.parts),reverse=True):
 if not p.is_dir() or any(x in p.relative_to(R).parts for x in ('.git','.agents','.thesis-venv','.workflow-tests','archive')):continue
 assert p.resolve().is_relative_to(R)
 if not any(p.iterdir()):p.rmdir();removed.append(p.relative_to(R).as_posix())
(A/'moves.json').write_text(json.dumps([dict(old=Path(a).relative_to(R).as_posix(),new=Path(b).relative_to(R).as_posix()) for a,b in M.items()],ensure_ascii=False,indent=2),encoding='utf-8')
(A/'removed-empty-directories.json').write_text(json.dumps(removed,ensure_ascii=False,indent=2),encoding='utf-8')
# Parent Wiki navigation refers into this project, update relative destinations there.
for p in (R.parent/'index.md',R.parent/'log.md'):
 t=p.read_text(encoding='utf-8-sig');new=rewrite(t,p.parent,p.parent)
 if new!=t:p.write_text(new,encoding='utf-8')
print('Moved',len(M),'files; removed',len(removed),'empty directories')
