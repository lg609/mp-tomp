from common import *
import argparse, shutil
p=argparse.ArgumentParser(description='Register an experiment and copy original inputs without changing them')
p.add_argument('topic',choices='DYN VIB ELE LRN INT'.split())
p.add_argument('--date',required=True,type=datetime.date.fromisoformat)
p.add_argument('--purpose',required=True)
p.add_argument('--raw',nargs='+',type=Path,default=[])
a=p.parse_args()
root()
base=Path(config('config/thesis_config.yaml')['paths']['experiments'])
idx=base/'experiment_index.csv'
ids={row['id'] for row in table(idx)[1]}
if len({f.name.lower() for f in a.raw})!=len(a.raw) or not all(f.is_file() for f in a.raw):
    p.error('Require distinct existing input files')
for i in range(1,1000):
    eid=f'{a.topic}_{a.date:%Y%m%d}_{i:03d}'
    folder=base/'raw_data'/eid
    meta=base/'metadata'/(eid+'.yaml')
    if eid not in ids and not folder.exists() and not meta.exists(): break
else: raise SystemExit('Daily sequence exhausted')
folder.mkdir(parents=True)
meta.parent.mkdir(parents=True,exist_ok=True)
m=config(base/'metadata/template.yaml')
m.update(id=eid,date=a.date.isoformat(),purpose=a.purpose,raw_files=[])
for f in a.raw:
    out=folder/f.name
    with f.open('rb') as src,out.open('xb') as dst: shutil.copyfileobj(src,dst)
    h=digest(out)
    if h!=digest(f): raise IOError('Copy mismatch')
    m['raw_files'].append(dict(path=out.as_posix(),sha256=h,origin=str(f.resolve())))
with meta.open('x',encoding='utf-8') as f: yaml.safe_dump(m,f,allow_unicode=True,sort_keys=False)
put(idx,'id',dict(id=eid,date=m['date'],purpose=a.purpose,metadata=meta.as_posix(),status='待核',updated_at=now()),True)
print(meta)
