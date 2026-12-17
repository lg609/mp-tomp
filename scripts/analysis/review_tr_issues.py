"""Read-only, project-scoped GitLab issue evidence collection. No credentials saved."""
import concurrent.futures as cf
import json
import os
from pathlib import Path
import urllib.parse
import urllib.request
import urllib.error

ROOT = Path('90-sources/tr-issue-review-2026-12-09')
BASE = 'http://git.aubo-robotics.cn:8001/api/v4/projects/602'
KEYS = ['iid','title','description','state','labels','created_at','updated_at','closed_at','web_url','user_notes_count']

def get(path, params=None):
    token = os.environ.get('GITLAB_TOKEN') or os.environ.get('GL_TOKEN')
    url = BASE + path + ('?' + urllib.parse.urlencode(params) if params else '')
    req = urllib.request.Request(url, headers={'PRIVATE-TOKEN':token})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r), r.headers.get('X-Next-Page')

def search(term):
    items, page = [], 1
    try:
        while page <= 10:
            data, nxt = get('/issues', {'state':'all','scope':'all','search':term,'per_page':100,'page':page,'order_by':'created_at','sort':'desc'})
            items.extend({k:i.get(k) for k in KEYS} for i in data)
            if not nxt:
                return {'query':term,'complete':True,'pages':page,'issues':items}
            page = int(nxt)
        return {'query':term,'complete':False,'stop_reason':'10 page budget','issues':items}
    except Exception as e:
        return {'query':term,'complete':False,'error':type(e).__name__+': '+str(e),'issues':items}

def main():
    ROOT.mkdir(exist_ok=True)
    terms = ['振动','抖动','jerk','欠压','过压','轨迹规划','动力学','力矩','加速度','时间最优','功率','速度倍率','超调','节拍']
    results = []
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(search,terms):
            results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k!='issues'} | {'count':len(result['issues'])},ensure_ascii=True),flush=True)
    (ROOT/'search-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
    unique = {i['iid']:i for r in results for i in r['issues']}
    (ROOT/'issues.json').write_text(json.dumps(sorted(unique.values(),key=lambda x:x['iid'],reverse=True),ensure_ascii=False,indent=2),encoding='utf-8')
    print('Unique issues:',len(unique))

if __name__ == '__main__':
    main()
