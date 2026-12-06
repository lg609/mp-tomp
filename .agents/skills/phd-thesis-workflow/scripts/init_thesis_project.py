from common import *
import argparse
p=argparse.ArgumentParser(description='Add missing project files only. Existing paths are preserved.')
p.add_argument('directory',type=Path)
a=p.parse_args()
r=a.directory.resolve()
r.mkdir(parents=True,exist_ok=True)
def add(name,body):
    f=r/name
    f.parent.mkdir(parents=True,exist_ok=True)
    if not f.exists():
        with f.open('x',encoding='utf-8',newline='') as out: out.write(body)
        print('+',name)
for dest,src in [('config/thesis_config.yaml','thesis_config_template.yaml'),('config/figure_style.yaml','figure_style.yaml'),('config/thesis.mplstyle','thesis.mplstyle'),(str(INDEX),'figure_index_template.csv'),('05-experiments/metadata/template.yaml','experiment_metadata_template.yaml')]:
    add(dest,(A/src).read_text(encoding='utf-8-sig'))
for group,subs in {
'01-thesis':'chapters drafts revisions exports',
'03-literature':'papers standards bibliography reading_notes literature_review',
'04-methods':'dynamics vibration electromechanical learning_robust integrated_planning',
'05-experiments':'protocols raw_data processed_data calibration metadata results reports',
'90-sources':'规范',
'figures':'source/pptx source/svg source/scripts svg pdf png_600dpi tiff previews logs',
'presentations':'research_framework proposal midterm defense conferences',
'scripts':'figures data_processing analysis validation manuscript',
'research':'research_plan scientific_questions innovations theoretical_derivations experiment_tasks meeting_notes weekly_progress',
'publications':'','archive':''}.items():
    (r/group).mkdir(exist_ok=True)
    for sub in subs.split(): (r/group/sub).mkdir(parents=True,exist_ok=True)
add('05-experiments/experiment_index.csv','id,date,purpose,metadata,status,updated_at\n')
add('03-literature/reference_index.csv','id,title,author,year,doi,source_file,chapter,verified,notes\n')
add('90-sources/material_index.csv','id,origin,source_file,sha256,version,chapter,disclosure,notes\n')
add('.gitignore',(A/'gitignore.txt').read_text(encoding='utf-8'))
add('AGENTS.md',(A/'project_rules.md').read_text(encoding='utf-8'))
add('README.md','# 博士论文工程\n\n从 AGENTS.md 和 config/thesis_config.yaml 开始。运行命令见 .agents/skills/phd-thesis-workflow/references/commands.md。跨工程使用时复制技能包并核对题目、规范和主稿。\n')
add('CHANGELOG.md','# 变更记录\n\n- '+now()[:10]+' 补齐论文工程目录、配置与空索引。保留既有来源与草稿。\n')

