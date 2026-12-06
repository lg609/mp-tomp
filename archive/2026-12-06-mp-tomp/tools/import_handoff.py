from pathlib import Path
import csv,json,re,hashlib,shutil,difflib,os,datetime,subprocess
import yaml
R=Path.cwd(); PK=R/'01-thesis/论文思路'; A=R/'archive/2026-12-06-handoff'; NEW=[]; MOVES={}; TODAY='2026-12-06'
# Recover the complete move ledger from the pre-import inventory on a retry.
if (A/'pre-import/inventory.json').exists():
 pool={hashlib.sha256(p.read_bytes()).hexdigest():p for p in R.rglob('*') if p.is_file() and not any(x in p.parts for x in ('archive','.git','.thesis-venv','.workflow-tests'))}
 for item in json.loads((A/'pre-import/inventory.json').read_text(encoding='utf-8')):
  old=R/item['path'];candidate=pool.get(item['sha256'])
  if not old.exists() and candidate:MOVES[old.as_posix()]=candidate.as_posix()
def text(p):return Path(p).read_text(encoding='utf-8-sig')
def save(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.rstrip()+'\n',encoding='utf-8',newline='\n');NEW.append(p.relative_to(R).as_posix())
def csvwrite(p,rows,fields=None):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fields or list(rows[0]));w.writeheader();w.writerows(rows)
 NEW.append(p.relative_to(R).as_posix())
def page(p,title,body,typ='chapter'):
 rel=Path(p);src=os.path.relpath(PK/'博士论文思路.md',(R/rel).parent).replace('\\','/')
 save(p,f'---\ntitle: {title}\ncreated: {TODAY}\nupdated: {TODAY}\ntype: {typ}\ntags: [phd, dissertation, motion-planning]\nsources: ["{src}"]\n---\n\n# {title}\n\n'+body)
def move(old,new):
 src=R/old;dst=R/new
 if not src.exists():return
 assert src.resolve().is_relative_to(R) and dst.resolve().is_relative_to(R)
 dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.exists():raise FileExistsError(dst)
 shutil.move(src,dst);MOVES[src.as_posix()]=dst.as_posix()
if (R/'research/meeting_notes/handoff-import-report.md').exists():
 raise SystemExit('One-time import already completed. Review existing files before any new import.')
# Sources remain recorded byte-for-byte in pre-import text snapshots.
for p in sorted((PK/'figures').rglob('*')):
 if p.is_file():move(p.relative_to(R),Path('figures')/p.parent.name/p.name)
for p in list(R.glob('*.docx')):move(p.name,Path('01-thesis/drafts')/p.name)
for p in list(R.glob('*.pptx')):move(p.name,Path('presentations/research_framework')/p.name)
move('专业实践的实践计划与内容.md','research/research_plan/专业实践的实践计划与内容.md')
move('90-sources/论文插图_可编辑源图.pptx','figures/source/pptx/论文插图_可编辑源图.pptx')
move('90-sources/博士论文插图合集_矢量版.pdf','figures/pdf/atlas/博士论文插图合集_矢量版.pdf')
# Resolve relative links against their PRE-MOVE locations, then point to canonical resources.
def rewrite(t,oldbase,newbase):
 def link(m):
  label,u=m.group(1),m.group(2);raw=u.strip('<>').replace('\\','/')
  if re.match(r'^(https?:|mailto:|#|data:)',raw):return m[0]
  path,sep,anchor=raw.partition('#'); old=(oldbase/path).resolve(); target=Path(MOVES.get(old.as_posix(),old.as_posix()))
  # Images in delivery resolve to canonical library even after source moved.
  if old.is_relative_to(PK/'figures'):target=R/'figures'/old.relative_to(PK/'figures')
  return label+'('+os.path.relpath(target,newbase).replace('\\','/')+(sep+anchor if sep else '')+')'
 return re.sub(r'(!?\[[^\]]*\])\(([^)]+)\)',link,t)
for p in list(R.rglob('*.md')):
 if any(x in p.parts for x in ('archive','.git','.thesis-venv','.workflow-tests')):continue
 if '.agents' in p.parts or 'phd-thesis-workflow-chatgpt-web' in p.parts:continue
 oldname=next((old for old,new in MOVES.items() if new==p.as_posix()),p.as_posix())
 old=text(p);new=rewrite(old,Path(oldname).parent,p.parent)
 if old!=new:save(p.relative_to(R),new)
# Version comparison uses raw original snapshots, not rewritten paths.
orig=A/'pre-import/01-thesis/论文思路'
a=text(orig/'博士论文思路_2.md');b=text(orig/'博士论文思路.md')
save('01-thesis/revisions/handoff-v1.1.diff',''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='博士论文思路_2.md（原稿候选）',tofile='博士论文思路.md（V1.1）')))
current=text(PK/'博士论文思路.md')
# Keep exact imported research and conditionals; distribute sections into separately traceable chapter pages.
markers=['## **3.1 研究内容一','## **3.2 研究内容二','## **3.3 研究内容三','## **3.4 研究内容四','# **五、整篇','# **六、博士','# **七、博士','# **八、博士','# **十一、近期','# **十二、机电','# **十三、最终']
def sliceof(start,end):return current[current.index(start):current.index(end)].strip()
parts=[('ch03_dynamics','第三章动力学研究材料',sliceof(markers[0],markers[1])),('ch04_vibration','第四章保路径输入整形与联合时间优化',sliceof(markers[1],markers[2])),('ch05_electromechanical','第五章电气动态可行域研究材料',sliceof(markers[2],markers[3])),('ch06_learning_robust','第六章机理与数据融合研究材料',sliceof(markers[3],markers[4])),('ch02_theoretical_foundation','第二章统一动态可行域理论材料',sliceof(markers[4],markers[5])),('ch07_system_integration','第七章联合验证与耦合分析',sliceof(markers[9],markers[10]))]
for folder,title,body in parts:
 path=Path('01-thesis/chapters')/folder/'handoff-v1.1.md';body=rewrite(body,PK,(R/path).parent)
 page(path,title,'**状态为研究方案及条件性推导，未完成理论证明或实机验证。** 原交接包中关于查新、期刊和方法效果的判断仍待核。源文献编号以待核验库为准。\n\n'+body+'\n\n[待核文献](../../../03-literature/pending/reference_candidates.csv) · [研究任务](../../../research/experiment_tasks/handoff-tasks.md)')
# Literature reading source kept independently, paths corrected.
litpath=Path('03-literature/reading_notes/handoff-v1.1-literature.md')
page(litpath,'V1.1 分方向文献调研', '**所有条目待核验，交接中的检索状态不等于本地全文审读。**\n\n'+rewrite(text(PK/'参考文献调研.md'),PK,(R/litpath).parent),'summary')
# Use actual existing authority paths, preserving fixed title/outline and seed relation.
c=yaml.safe_load(text(R/'config/thesis_config.yaml'));c.update(research_source='01-thesis/论文思路/博士论文思路_2.md',research_revision='01-thesis/论文思路/博士论文思路.md',research_revision_status='V1.1 研究方案，待验证',candidate_manuscript='01-thesis/drafts/博士学位论文_多物理约束时间最优运动规划_V0.1.docx')
save('config/thesis_config.yaml',yaml.safe_dump(c,allow_unicode=True,sort_keys=False))
# Initialization template synced separately after permission check.
# Append to original figure table, retaining existing columns and rows.
idx=R/'figures/figure_index.csv'
with idx.open(encoding='utf-8-sig',newline='') as f:
 reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
for png in sorted((R/'figures/png_600dpi').glob('*.png')):
 n=int(png.name[:2]);fid=f'fig_library_v1_{n:02}';desc='假设算例' if n in (2,7) else '简化数值仿真' if n==3 else '理论或拟研究框架'
 if any(r['figure_id']==fid for r in rows):continue
 row=dict.fromkeys(fields,'');row.update(figure_id=fid,title_cn=png.stem[3:],figure_type='框架/示意' if n!=3 else '曲线',evidence_type=desc,source_file='figures/source/pptx/论文插图_可编辑源图.pptx',source_slide=str(n),svg_path='figures/svg/'+png.stem+'.svg',pdf_path='figures/pdf/'+png.stem+'.pdf',png_path=png.relative_to(R).as_posix(),status='待验证',version='V1.0',updated_at=TODAY,notes='HANDOFF声明源图库V1.0；页码对应关系待逐页核对；未重新导出。09为集合关系示意。')
 rows.append(row)
csvwrite('figures/figure_index.csv',rows,fields)
# Reproducible evidence of moves and initial snapshot.
save('research/meeting_notes/handoff-moves.json',json.dumps([{'from':os.path.relpath(a,R).replace('\\','/'),'to':os.path.relpath(b,R).replace('\\','/')} for a,b in MOVES.items()],ensure_ascii=False,indent=2))
save('research/meeting_notes/handoff-generated-files.json',json.dumps(NEW,ensure_ascii=False,indent=2))
print('Moved',len(MOVES),'files, produced',len(NEW),'files')

