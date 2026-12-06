from pathlib import Path
import json,re,csv,hashlib,zipfile,subprocess
import pymupdf as pdf
R=Path.cwd();A=R/'archive/2026-12-06-mp-tomp'
missing=[];checked=0
for p in R.rglob('*.md'):
 if any(x in p.relative_to(R).parts for x in ('.git','.agents','.thesis-venv','.workflow-tests','archive','phd-thesis-workflow-chatgpt-web')):continue
 t=p.read_text(encoding='utf-8-sig');checked+=1
 for m in re.finditer(r'!?\[[^\]]*\]\(',t):
  i=m.end();start=i;depth=1
  while i<len(t) and depth:
   if t[i]=='(' and t[i-1]!='\\':depth+=1
   if t[i]==')' and t[i-1]!='\\':depth-=1
   i+=1
  u=t[start:i-1].strip('<>').replace('\\','/').split('#')[0]
  if not u or re.match('^[a-z]+:',u):continue
  if not (p.parent/u).exists():missing.append([p.relative_to(R).as_posix(),u])
empty=[p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_dir() and not any(x in p.relative_to(R).parts for x in ('.git','.agents','.thesis-venv','.workflow-tests','archive')) and not any(p.iterdir())]
testempty=[str(p) for p in (R/'.workflow-tests/mp-tomp-minimal').rglob('*') if p.is_dir() and not any(p.iterdir())]
move=json.loads((A/'moves.json').read_text(encoding='utf-8'));lookup={m['old']:m['new'] for m in move};before=json.loads((A/'before.json').read_text(encoding='utf-8'));binary=[]
for name,h in before.items():
 if Path(name).suffix in ('.docx','.pptx','.pdf','.png','.svg'):
  p=R/lookup.get(name,name);binary.append(p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==h)
assert all(binary)
old=R/'01-thesis/drafts/博士学位论文_多物理约束时间最优运动规划_V0.1.docx';new=R/'01-thesis/drafts/MP-TOMP_博士学位论文_V0.2.docx'
with zipfile.ZipFile(old) as a,zipfile.ZipFile(new) as b:
 changedparts=[n for n in a.namelist() if a.read(n)!=b.read(n)];assert changedparts==['word/document.xml']
a=pdf.open(R/'.workflow-tests/mp-tomp'/(old.stem+'.pdf'));b=pdf.open(R/'.workflow-tests/mp-tomp'/(new.stem+'.pdf'));changedpages=[i+1 for i in range(len(a)) if a[i].get_pixmap(matrix=pdf.Matrix(.5,.5)).samples!=b[i].get_pixmap(matrix=pdf.Matrix(.5,.5)).samples]
fields_missing=[]
p=R/'90-sources/material_index.csv'
with p.open(encoding='utf-8-sig',newline='') as f:rd=csv.DictReader(f);fields=rd.fieldnames;rows=list(rd)
for row in rows:
 q=R/lookup.get(row['source_file'],row['source_file']);row['source_file']=q.relative_to(R).as_posix()
 if q.is_file():row['sha256']=hashlib.sha256(q.read_bytes()).hexdigest()
 else:fields_missing.append(row['source_file'])
with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fields);w.writeheader();w.writerows(rows)
res=dict(active_markdown_checked=checked,broken_links=missing,remaining_empty_directories=empty,initializer_empty_directories=testempty,original_binary_files_preserved=all(binary),docx_changed_parts=changedparts,word_page_count=[len(a),len(b)],word_changed_pages=changedpages,material_index_missing=fields_missing,visible_top_level_directories=[p.name for p in R.iterdir() if p.is_dir() and not p.name.startswith('.')])
(A/'validation.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8');(A/'git-after.txt').write_bytes(subprocess.check_output(['git','status','--porcelain=v1','-uall']))
print(json.dumps(res,ensure_ascii=False,indent=2));assert not missing and not empty and not testempty and not fields_missing
