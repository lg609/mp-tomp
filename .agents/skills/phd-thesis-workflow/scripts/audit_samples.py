"""Read-only CSV timing audit. No implicit cleaning, interpolation or resampling."""
from common import *
import argparse, json, math, statistics
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('file',type=Path)
p.add_argument('--time',required=True,help='Exact timestamp column')
p.add_argument('--unit',required=True,choices=['s','ms','us','ns'])
p.add_argument('--encoding',default='utf-8-sig')
a=p.parse_args()
scale=dict(s=1,ms=1e-3,us=1e-6,ns=1e-9)[a.unit]
with a.file.open(encoding=a.encoding,newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames or []
    if a.time not in fields or len(set(fields))!=len(fields): p.error('Missing time field or duplicate headers')
    missing=dict.fromkeys(fields,0)
    seen=set()
    dt=[]
    last=None
    invalid=duplicates=backwards=count=0
    for row in reader:
        count+=1
        if None in row: raise ValueError(f'Extra fields at record {count}')
        for k in fields:
            if (row[k] or '').strip().lower() in ('','nan','na','null','none'): missing[k]+=1
        try:
            t=float(row[a.time])
            if not math.isfinite(t): raise ValueError()
        except (TypeError,ValueError):
            invalid+=1
            last=None
            continue
        duplicates+=int(t in seen)
        seen.add(t)
        if last is not None:
            delta=(t-last)*scale
            backwards+=int(delta<0)
            if delta>0: dt.append(delta)
        last=t
print(json.dumps(dict(file=str(a.file),sha256=digest(a.file),rows=count,time_field=a.time,input_unit=a.unit,
    missing=missing,invalid_time=invalid,repeated_timestamps=duplicates,backward_steps=backwards,
    positive_interval_s=dict(min=min(dt),median=statistics.median(dt),max=max(dt)) if dt else None,
    note='Log intervals only. Verify actual sensor refresh, synchronization and physical units separately.'),ensure_ascii=False,indent=2))

