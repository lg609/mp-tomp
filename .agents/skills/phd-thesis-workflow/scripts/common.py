from pathlib import Path
import csv, datetime, hashlib, os, re, tempfile
import yaml

BASE = Path(__file__).resolve().parents[1]
A = BASE/'assets'
INDEX = Path('figures/figure_index.csv')

def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')

def digest(p):
    h = hashlib.sha256()
    with open(p,'rb') as f:
        for part in iter(lambda:f.read(1048576),b''):
            h.update(part)
    return h.hexdigest()

def config(p):
    return yaml.safe_load(Path(p).read_text(encoding='utf-8-sig'))

def table(p=INDEX):
    with open(p,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        rows=list(reader)
        if any(None in r for r in rows) or len(set(reader.fieldnames))!=len(reader.fieldnames):
            raise ValueError(f'Invalid CSV columns: {p}')
        return reader.fieldnames,rows

def put(p,key,values,insert=False):
    fields,rows=table(p)
    ids=[r[key] for r in rows]
    if len(set(ids))!=len(ids) or not values.get(key):
        raise ValueError('Duplicate or empty key')
    if values[key] in ids:
        if insert: raise FileExistsError(values[key])
        rows[ids.index(values[key])].update(values)
    else: rows.append(values)
    fields+=sorted(set(values)-set(fields))
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8-sig',newline='',dir=p.parent,delete=False) as f:
        w=csv.DictWriter(f,fields)
        w.writeheader()
        w.writerows(rows)
    os.replace(f.name,p)

def check_id(s):
    if not re.fullmatch(r'fig_[a-z0-9]+(?:_[a-z0-9]+)*',s):
        raise ValueError(f'Invalid figure_id: {s}')
    return s

def root():
    if not Path('config/thesis_config.yaml').is_file():
        raise SystemExit('Run from the initialized project root')

