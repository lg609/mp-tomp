from pathlib import Path
import csv,json,re,hashlib,collections,html
R=Path.cwd();P=R/'03-literature/pending';src=R/'01-thesis/论文思路/reference_index.csv'
def norm(x):return re.sub('[^a-z0-9]','',html.unescape(x).lower())
def write(p,rows,fields=None):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fields or list(rows[0]));w.writeheader();w.writerows(rows)
def date(v):return '-'.join(str(x).zfill(2) if i else str(x) for i,x in enumerate(v.get('date-parts',[[]])[0]))
source=list(csv.DictReader(src.open(encoding='utf-8-sig')));out=[]
for r in source:
 d=json.loads((P/'metadata_cache'/(r['ref_id']+'.json')).read_text(encoding='utf-8'));m=d.get('record',{}) if d.get('accepted') else {};url=r['source_url'];doi_hint=re.search(r'10\.\d{4,9}/[^?\s]+',url)
 if m:st='Crossref题名匹配，待人工与全文核验'
 elif d.get('record'):st='题名/链接不匹配，待核' if doi_hint else '检索候选未达到题名阈值，待核'
 else:st='元数据待补（'+d.get('error','查询无匹配')[:75]+')'
 full='有预印本入口，未下载或审读' if 'arxiv.org/abs/' in url else '有PDF入口，未下载或审读' if '.pdf' in url.lower() else '有机构全文入口，未下载或审读' if 'elib.dlr.de' in url else '获取状态待核'
 pdfs=[x.get('URL','') for x in m.get('link',[]) if 'pdf' in x.get('content-type','').lower()]
 out.append(dict(ref_id=r['ref_id'],topic=r['topic'],title=r['title_or_search_record'],canonical_title=' '.join(m.get('title',[])),authors='; '.join(' '.join([a.get('given',''),a.get('family','')]).strip() for a in m.get('author',[])),publication_date=date(m.get('published',{})),online_date=date(m.get('published-online',{})),print_date=date(m.get('published-print',{})),venue='; '.join(m.get('container-title',[])),doi=m.get('DOI',''),source_doi_hint=doi_hint[0] if doi_hint else '',source_url=url,metadata_url=d.get('endpoint',''),metadata_status=st,match_score=d.get('score',''),full_text_status=full,full_text_url=('https://arxiv.org/pdf/'+url.split('/abs/')[-1] if 'arxiv.org/abs/' in url else pdfs[0] if pdfs else ''),reading_priority=r['reading_priority'],research_relevance=r['research_relevance'],original_status=r['verification_status'],canonical_id='',duplicate_of='',checked_at='2026-12-06',cache_file='metadata_cache/'+r['ref_id']+'.json'))
seen={};canon=[]
for r in out:
 key='doi:'+r['doi'].lower() if r['doi'] else 'title:'+norm(r['title'])
 # Title equivalence also captures duplicate DOI-less clues.
 match=seen.get(key) or seen.get('title:'+norm(r['title']))
 if match:r.update(canonical_id=match,duplicate_of=match)
 else:
  r['canonical_id']=r['ref_id'];seen[key]=r['ref_id'];seen['title:'+norm(r['title'])]=r['ref_id'];canon.append(r)
write(P/'reference_candidates.csv',out);write(P/'canonical_candidates.csv',canon)
for topic in 'DVEL':write(P/(topic+'-candidates.csv'),[r for r in canon if r['topic']==topic])
conf=[r for r in out if r['metadata_status'].startswith('题名/')];write(P/'metadata_conflicts.csv',conf,list(out[0]))
# Existing formal index stays review-gated. Only add candidate registry rows.
formal=R/'03-literature/reference_index.csv'
with formal.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;existing=list(reader)
existing=[r for r in existing if not r['id'].startswith('handoff-v1.1-')]
for r in canon:existing.append(dict(id='handoff-v1.1-'+r['ref_id'],title=r['title'],author=r['authors'],year=r['publication_date'][:4],doi=r['doi'],source_file='03-literature/pending/canonical_candidates.csv',chapter={'D':'3','V':'4','E':'5','L':'6'}[r['topic']],verified='待核验，禁直接作为正式引文',notes=r['metadata_status']+'；全文未审读'))
write(formal,existing,fields)
stats=dict(imported=len(out),canonical=len(canon),duplicates=len(out)-len(canon),metadata_matched=sum(bool(r['doi']) for r in out),conflicts=len(conf),incomplete=sum(not r['doi'] for r in out),by_topic=dict(collections.Counter(r['topic'] for r in canon)))
(P/'import_stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8');print(stats)

