from pathlib import Path
import re,json,csv,hashlib,collections,os
from urllib.parse import unquote
from PIL import Image
import pymupdf as pdf
R=Path.cwd();OUT=R/'research/meeting_notes';old=json.loads((R/'archive/2026-12-06-handoff/pre-import/inventory.json').read_text(encoding='utf-8'))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
move=json.loads((OUT/'handoff-moves.json').read_text(encoding='utf-8'));before={r['path']:r for r in old}
movecheck=[dict(m,sha256=h(R/m['to']),original_sha256=before[m['from']]['sha256']) for m in move]
assert all(m['sha256']==m['original_sha256'] for m in movecheck if Path(m['to']).suffix.lower()!='.md')
missing=[];formula=[];checked=0
for p in R.rglob('*.md'):
 if any(x in p.parts for x in ('.git','.agents','.thesis-venv','.workflow-tests','archive','phd-thesis-workflow-chatgpt-web')):continue
 t=p.read_text(encoding='utf-8-sig');checked+=1
 for m in re.finditer(r'!?\[[^\]]*\]\(',t):
  i=m.end();start=i;depth=1
  while i<len(t) and depth:
   if t[i]=='(' and (not i or t[i-1]!='\\'):depth+=1
   if t[i]==')' and (not i or t[i-1]!='\\'):depth-=1
   i+=1
  u=t[start:i-1].strip('<>').replace('\\','/').split('#')[0]
  if not u or re.match('^[a-z]+:',u):continue
  if not (p.parent/unquote(u)).exists():missing.append(dict(file=p.relative_to(R).as_posix(),target=u))
 if p.name=='handoff-v1.1.md' or p==R/'01-thesis/论文思路/博士论文思路.md':
  blocks=re.findall(r'\$\$(.*?)\$\$',t,re.S);problems=[]
  if t.count('$$')%2:problems.append('unpaired $$')
  for n,b in enumerate(blocks,1):
   depth=0
   for x in re.finditer(r'(?<!\\)[{}]',b):depth+=1 if x[0]=='{' else -1
   if depth:problems.append([n,'braces',depth])
   if collections.Counter(re.findall(r'\\begin\{([^}]+)\}',b))!=collections.Counter(re.findall(r'\\end\{([^}]+)\}',b)):problems.append([n,'environment'])
  formula.append(dict(file=p.relative_to(R).as_posix(),display_blocks=len(blocks),problems=problems))
# Preserve all original V1.1 display mathematics byte-for-byte.
source=R/'01-thesis/论文思路/博士论文思路.md';backup=R/'archive/2026-12-06-handoff/pre-import/01-thesis/论文思路/博士论文思路.md'
assert re.findall(r'\$\$(.*?)\$\$',source.read_text(encoding='utf-8-sig'),re.S)==re.findall(r'\$\$(.*?)\$\$',backup.read_text(encoding='utf-8-sig'),re.S)
figure=[]
for p in sorted((R/'figures/png_600dpi').glob('*.png')):
 with Image.open(p) as im:im.load();row=dict(id=p.name[:2],pixels=im.size,dpi=im.info.get('dpi'),sha256=h(p))
 for ext in ('pdf','svg'):
  q=R/'figures'/ext/(p.stem+'.'+ext)
  with pdf.open(q) as d:
   d[0].get_pixmap(matrix=pdf.Matrix(.35,.35));row[ext+'_readable']=True
   if ext=='pdf':row['vector_drawings']=len(d[0].get_drawings())
 figure.append(row)
# Every initial non-text file must survive at the same location or recorded destination.
ledger={m['from']:m['to'] for m in move};preserved=[]
for item in old:
 p=R/ledger.get(item['path'],item['path'])
 if Path(item['path']).suffix not in ('.md','.yaml','.csv','.mplstyle'):
  preserved.append(p.is_file() and h(p)==item['sha256'])
assert all(preserved)
res=dict(date='2026-12-06',markdown_files_checked=checked,missing_local_links=missing,formula_checks=formula,formula_scope='结构检查；未执行完整TeX排版或理论证明',original_v1_1_display_math_unchanged=True,figures=figure,all_initial_binary_sources_preserved=all(preserved),moved_files=len(move),new_research_results=False)
(OUT/'handoff-validation.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
# Reconcile material-index hashes after navigation and report updates.
idx=R/'90-sources/material_index.csv'
with idx.open(encoding='utf-8-sig') as f:rd=csv.DictReader(f);fields=rd.fieldnames;items=list(rd)
known={x['source_file'] for x in items}
for p in [OUT/'handoff-import-report.md',OUT/'handoff-validation.json']:
 rel=p.relative_to(R).as_posix()
 if rel not in known:items.append(dict(id='mat_'+hashlib.sha256(rel.encode()).hexdigest()[:12],origin='本地整理产物',source_file=rel,sha256=h(p),version='V1.1-local-r1',chapter='',disclosure='本地使用，公开前审核',notes='待研究验证'))
for x in items:
 p=R/x['source_file']
 if p.is_file():x['sha256']=h(p)
with idx.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fields);w.writeheader();w.writerows(items)
modified=[]
for p in R.rglob('*'):
 if not p.is_file() or any(x in p.parts for x in ('.git','.thesis-venv','.workflow-tests','archive')):continue
 rel=p.relative_to(R).as_posix()
 if rel=='research/meeting_notes/handoff-modified-files.csv':continue
 v=h(p)
 if rel not in before or before[rel]['sha256']!=v:modified.append(dict(path=rel,change='modified' if rel in before else 'added_or_moved',sha256=v))
for m in move:modified.append(dict(path=m['from'],change='moved_to '+m['to'],sha256=before[m['from']]['sha256']))
with (OUT/'handoff-modified-files.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,['path','change','sha256']);w.writeheader();w.writerows(modified)
print('Local missing links',missing);print('Formulas',len(formula),'pages, issues',sum(len(x['problems']) for x in formula));print('Images',len(figure),'all read/rendered; binary sources preserved',all(preserved));print('Changed/moved manifest rows',len(modified))
