"""Build an explicitly reviewed, text-only ChatGPT Project snapshot."""
import argparse, hashlib, io, os, re, tempfile, zipfile
from pathlib import Path
import yaml

SK=Path(__file__).resolve().parents[1]
ROOT=SK.parents[2]
REF=SK/'references'
OUT=ROOT/'chatgpt_web'
ZIP=ROOT/'phd-thesis-workflow-chatgpt-web.zip'
PRE=ROOT/'.workflow-tests/web-review'
MAP={'PROJECT_INSTRUCTIONS.md':'web_instructions','SKILL.md':'web_skill',
     'academic_figure_standard.md':'figures','figure_export_workflow.md':'export',
     'thesis_project_structure.md':'project','experiment_data_management.md':'experiments',
     'chatgpt_codex_collaboration.md':'collaboration','academic_integrity.md':'integrity',
     'quality_checklist.md':'quality','beihang.md':'beihang','SETUP.md':'web_setup'}
NAMES=set(MAP)|{'thesis_research_context.md','figure_style.yaml','VERSION.md'}

def require(test,why):
    if not test: raise ValueError(why)

def read(p): return p.read_text(encoding='utf-8-sig')
def sha(b): return hashlib.sha256(b).hexdigest()
def ref(name): return read(REF/(name+'.md')).strip()
def norm(t): return (t.strip()+'\n').encode('utf-8')

def outline(source,title):
    block=source.split('# **六、博士学位论文正式撰写目录**',1)[1].split('# **七、',1)[0]
    require('# **'+title+'**' in block,'Review title mismatch')
    block=block.split('## 前置部分',1)[1].split('**导师对学位论文的评语和答辩决议书**',1)[0]
    out=['### 前置部分','']
    chapters=sections=details=0
    sec=sub=0
    end=False
    for raw in block.splitlines():
        line=raw.strip().replace('**','')
        if not line: continue
        if re.fullmatch(r'## 第[一二三四五六七]章\s+.+',line):
            chapters+=1
            require(line.startswith('## 第'+'一二三四五六七'[chapters-1]+'章'),'Chapter order')
            sec=0
            out.extend(['','#'+line,''])
        elif line=='## 结论':
            end=True
            out.extend(['','### 结论',''])
        elif not chapters or end:
            if line in ('参考文献','附录','攻读博士学位期间取得的研究成果','致谢','作者简介'):
                out.extend(['','### '+line,''])
            else: out.append('- '+line)
        elif re.fullmatch(r'\d+\.\d+\s+.+',line):
            sec+=1
            sub=0
            sections+=1
            require(line.split()[0]==f'{chapters}.{sec}','Section order')
            out.extend(['','#### '+line,''])
        elif re.fullmatch(r'\d+\.\d+\.\d+\s+.+',line):
            sub+=1
            details+=1
            require(line.split()[0]==f'{chapters}.{sec}.{sub}','Subsection order')
            out.append('- '+line)
        else: raise ValueError('Unexpected outline line. Review source before release.')
    require(chapters==7 and end and details>0,'Incomplete outline')
    out.extend(['','### 导师对学位论文的评语和答辩决议书'])
    print('chapters, sections, subsections:',chapters,sections,details)
    return '\n'.join(out)

BLOCK=re.compile(r'(?i)(?:(?<![a-z])[a-z]:[\\/]|/Users/|/home/|file:|\\\\[^\\\s]+\\|!\[|data:image|BEGIN [A-Z ]*PRIVATE KEY|(?:gh[pousr]_|github_pat_|glpat-|sk-|xox[baprs]-)[\w-]{10,}|AKIA[A-Z0-9]{16}|eyJ[\w-]{12,}\.[\w-]+\.|(?:password|passwd|secret|token|api[_-]?key|密码|口令|令牌)\s*[:=：]\s*\S+|[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?<!\d)1[3-9]\d{9}(?!\d)|(?<!\d)\d{17}[\dx](?!\d)|https?://(?!help\.openai\.com/))')

def scan(name,b):
    t=b.decode('utf-8')
    require(not t.startswith('\ufeff') and '\x00' not in t and '\ufffd' not in t and '{{OUTLINE}}' not in t,name+' invalid text')
    for i,line in enumerate(t.splitlines(),1):
        if re.fullmatch(r'- [\w.]+  \x60[0-9a-f]{64}\x60',line): continue
        require(not BLOCK.search(line),f'{name}:{i} sensitive pattern, inspect locally')
    require('面向高性能协作机器人的多物理约束时间最优运动规划方法研究' not in t and '高性能协作机器人多物理约束时间最优运动规划研究' not in t,name+' obsolete title')

def build():
    cfg=yaml.safe_load(read(ROOT/'config/thesis_config.yaml'))
    require(sha((ROOT/cfg['standard']).read_bytes())==cfg['standard_sha256'],'School PDF changed')
    for src,dst in [('figure_style.yaml','figure_style.yaml'),('thesis.mplstyle','thesis.mplstyle'),('thesis_config.yaml','thesis_config_template.yaml')]:
        require(read(ROOT/'config'/src)==read(SK/'assets'/dst),'Sync reviewed initialization template '+dst)
    release=yaml.safe_load(read(REF/'release.yaml'))
    title=cfg['title_cn']
    source=read(ROOT/cfg['research_source'])
    require(sha(source.encode('utf-8'))==release['reviewed_research_sha256'],'Research source changed. Review summary and outline, then refresh the local release fingerprint: '+sha(source.encode('utf-8')))
    docs={n:norm(ref(k)) for n,k in MAP.items()}
    context=ref('research').replace('{{OUTLINE}}',outline(source,title))
    docs['thesis_research_context.md']=norm(context)
    docs['figure_style.yaml']=norm(read(ROOT/'config/figure_style.yaml'))
    style=yaml.safe_load(docs['figure_style.yaml'])
    require(style['font_pt']==10.5 and style['school']['minimum_effective_dpi']==300,'Check school requirements')
    require(title in context and title in docs['PROJECT_INSTRUCTIONS.md'].decode(),'Title mismatch')
    version=release['version']
    require(re.fullmatch(r'\d+\.\d+\.\d+',version),'Invalid version')
    v=f"# phd-thesis-workflow {version}\n\n修改日期 {release['date']}。本地技能和网页版资料共用此版本。研究与规范以作者最新确认的本地来源为准。\n\n## 本次变更\n\n"
    v+='\n'.join('- '+x for x in release['changes'])
    v+='\n\n## 同步与核验\n\n在本地修订模块、核查脱敏预览、重新打包，再手动替换网页项目来源与项目指令。详见 SETUP.md。以下为除本文件外各文件的 SHA-256。\n\n'
    q=chr(96)
    v+='\n'.join('- '+n+'  '+q+sha(b)+q for n,b in sorted(docs.items()))
    docs['VERSION.md']=norm(v)
    require(set(docs)==NAMES,'Unexpected file list')
    for n,b in docs.items():
        scan(n,b)
        require(n in docs['SETUP.md'].decode(),'Missing manifest item '+n)
    return docs

def pack(docs):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w') as z:
        for n,b in sorted(docs.items()):
            item=zipfile.ZipInfo('chatgpt_web/'+n)
            item.create_system=0
            z.writestr(item,b,compress_type=zipfile.ZIP_DEFLATED)
    return buf.getvalue()

def verify_files(folder,docs):
    require(folder.is_dir() and not folder.is_symlink() and {p.name for p in folder.iterdir()}==set(docs),'Check file list '+folder.name)
    for n,b in docs.items():
        p=folder/n
        require(not p.is_symlink() and p.read_bytes()==b,'Modified file '+n)

def check_zip(raw,docs):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        require(not z.testzip() and sorted(z.namelist())==sorted('chatgpt_web/'+n for n in docs),'Invalid ZIP')
        for n,b in docs.items(): require(z.read('chatgpt_web/'+n)==b,'Archive differs '+n)

def write_dir(folder,docs):
    folder.mkdir(parents=True,exist_ok=True)
    require(folder.resolve()==folder and all(p.name in docs and p.is_file() and not p.is_symlink() for p in folder.iterdir()),'Unexpected output path or extra files')
    for n,b in docs.items():
        with tempfile.NamedTemporaryFile(dir=folder,delete=False) as f: f.write(b)
        os.replace(f.name,folder/n)
    verify_files(folder,docs)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--preview',action='store_true')
    g.add_argument('--publish',metavar='REVIEWED_SHA256')
    g.add_argument('--check',action='store_true')
    a=p.parse_args()
    docs=build()
    raw=pack(docs)
    check_zip(raw,docs)
    print(len(docs),'UTF-8 files; SHA256',sha(raw))
    if a.preview:
        write_dir(PRE,docs)
        print('Review',PRE)
        return
    if a.publish:
        require(a.publish==sha(raw),'Review hash mismatch')
        verify_files(PRE,docs)
        require(not ZIP.is_symlink(),'Unexpected link')
        if ZIP.exists() or OUT.exists():
            require(ZIP.is_file() and OUT.is_dir(),'Incomplete existing release. Preserve and inspect.')
            with zipfile.ZipFile(ZIP) as z:
                old={n:z.read('chatgpt_web/'+n) for n in NAMES}
            check_zip(ZIP.read_bytes(),old)
            verify_files(OUT,old)
            require(old==docs or old['VERSION.md'].splitlines()[0]!=docs['VERSION.md'].splitlines()[0],'Bump release version')
        write_dir(OUT,docs)
        with tempfile.NamedTemporaryFile(dir=ROOT,delete=False) as f: f.write(raw)
        os.replace(f.name,ZIP)
    verify_files(OUT,docs)
    check_zip(ZIP.read_bytes(),docs)
    print('Verified',ZIP)

if __name__=='__main__': main()


