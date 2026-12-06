from pathlib import Path
import csv,json,re,urllib.request,urllib.parse,concurrent.futures,difflib,time,html
ROOT=Path(__file__).resolve().parents[2]; SRC=ROOT/'01-thesis/论文思路/reference_index.csv'; OUT=ROOT/'03-literature/pending'; CACHE=OUT/'metadata_cache';CACHE.mkdir(parents=True,exist_ok=True)
rows=list(csv.DictReader(SRC.open(encoding='utf-8-sig')))
def norm(s):return re.sub(r'[^a-z0-9]','',html.unescape(s).lower())
def get(url):
 req=urllib.request.Request(url,headers={'User-Agent':'PhDReferenceAudit/1.0 (local academic metadata verification)'})
 with urllib.request.urlopen(req,timeout=18) as f:return json.load(f)
def worker(r):
 fn=CACHE/(r['ref_id']+'.json')
 if fn.exists() and not json.loads(fn.read_text(encoding="utf-8")).get("error"):return
 time.sleep(1.5); url=r['source_url']; title=r['title_or_search_record']; doi=re.search(r'10\.\d{4,9}/[^?\s]+',url); result={'id':r['ref_id'],'checked_at':'2026-12-06','source_title':title,'source_url':url}
 try:
  if 'scholar.google' in url and ('待核' in r['verification_status']):raise ValueError('Title clue requires manual search')
  if doi:
   endpoint='https://api.crossref.org/works/'+urllib.parse.quote(doi[0],safe=''); item=get(endpoint)['message']
  else:
   endpoint='https://api.crossref.org/works?'+urllib.parse.urlencode({'query.title':title,'rows':3}); items=get(endpoint)['message']['items']; item=max(items,key=lambda x:difflib.SequenceMatcher(None,norm(title),norm(' '.join(x.get('title',[])))).ratio())
  actual=' '.join(item.get('title',[])); score=difflib.SequenceMatcher(None,norm(title),norm(actual)).ratio();result.update(endpoint=endpoint,score=score,record=item,accepted=score>=.96)
 except Exception as e:result.update(error=str(e),accepted=False)
 fn.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(r['ref_id'],result.get('accepted'),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=1) as ex:list(ex.map(worker,rows))


