from pathlib import Path
import yaml,hashlib
R=Path.cwd();S=R/'.agents/skills/phd-thesis-workflow';A=R/'archive/2026-12-06-mp-tomp/skill-before'
def update(rel,t):
 p=S/rel
 if p.exists():
  b=A/rel;b.parent.mkdir(parents=True,exist_ok=True)
  if not b.exists():b.write_bytes(p.read_bytes())
 with p.open('r+',encoding='utf-8') as f:
  f.seek(0);f.write(t.rstrip()+chr(10));f.truncate()
def get(rel):return (S/rel).read_text(encoding='utf-8-sig')
init=get('scripts/init_thesis_project.py');start=init.index('for group,subs in {');end=init.index("add('05-experiments/experiment_index.csv'",start);init=init[:start]+'# Directories are created only as parents of actual files.\n'+init[end:];update('scripts/init_thesis_project.py',init)
exp=get('scripts/register_experiment.py').replace('folder.mkdir()','folder.mkdir(parents=True)\nmeta.parent.mkdir(parents=True,exist_ok=True)');update('scripts/register_experiment.py',exp)
exp=get('scripts/export_figures.py').replace("        with open('figures/logs/export.jsonl'","        Path('figures/logs').mkdir(parents=True,exist_ok=True)\n        with open('figures/logs/export.jsonl'");update('scripts/export_figures.py',exp)
c=yaml.safe_load((R/'config/thesis_config.yaml').read_text(encoding='utf-8-sig'));c['candidate_manuscript']='01-thesis/drafts/MP-TOMP_博士学位论文_V0.2.docx';c['project_version']='V1.2-local';(R/'config/thesis_config.yaml').write_text(yaml.safe_dump(c,allow_unicode=True,sort_keys=False),encoding='utf-8');update('assets/thesis_config_template.yaml',yaml.safe_dump(c,allow_unicode=True,sort_keys=False))
project='''# MP-TOMP 工程目录

项目简称 MP-TOMP，英文全称 Multi-Physics Time-Optimal Motion Planning。正式中文论文题名保持《协作机器人多物理约束时间最优运动规划方法研究》。英文项目全称和英文论文题名分别管理。

按需创建目录。已有文件所在父目录才保留，没有材料时不预建章、研究方向、投稿、汇报或实验子目录。不要重新运行旧的一次性整理脚本来恢复历史路径。初始化脚本只补齐实际配置与索引文件。

|位置|用途|
|---|---|
|motion-planning-home.md|日常研究入口和常用文件直达链接|
|01-thesis|论文与研究材料。chapters直接放各章Markdown，research-tasks.md/csv为任务，presentations为已有汇报，drafts为已有Word稿，论文思路为原始交接材料|
|03-literature|调研及文献索引。pending为待核表及必要的元数据缓存|
|04-methods|当前模型与方法材料，未来代码按实际内容建目录|
|05-experiments|已有实验方案，采集实际数据后再建raw_data等目录|
|figures|按格式管理已有图，source直接存可编辑源，figure_index.csv为唯一索引|
|90-sources|规范、原始讨论和历史网页包|
|archive|历史快照、一次性整理记录及移动清单|
|config、scripts|运行配置和实际维护工具|

先核独立Git根目录和用户修改。正式文件只有一个权威源，二进制另存新版本，原始数据只读。图逻辑键不因章节变化而改名。网页包只作为本地规范的生成快照，历史发行包保留版本标记。未经授权不提交、推送或外传。
''';update('references/project.md',project)
t=get('SKILL.md').replace('# 博士论文科研工作流','# MP-TOMP 博士论文科研工作流',1).replace('《协作机器人多物理约束时间最优运动规划方法研究》。','项目简称 MP-TOMP，英文全称 Multi-Physics Time-Optimal Motion Planning。中文论文题名《协作机器人多物理约束时间最优运动规划方法研究》。',1);t=t.replace('1. 从目标工程读取','目录按需创建，有实际文件时才建父目录。章节材料直接存于 01-thesis/chapters，任务清单位于 01-thesis/research-tasks.md。\n\n1. 从目标工程读取');update('SKILL.md',t)
for rel in ['references/research.md','references/web_skill.md','references/web_instructions.md']:
 t=get(rel);t='项目简称 **MP-TOMP**，英文全称 **Multi-Physics Time-Optimal Motion Planning**。\n\n'+t;update(rel,t)
t=get('references/commands.md');t+='\n\n## 按需建目录\n\n当前工程为 MP-TOMP。不预建空目录。图导出时建立对应格式和日志目录，实验登记时建立该次数据目录。章节材料直接放01-thesis/chapters，任务清单放01-thesis/research-tasks.md，已有汇报放01-thesis/presentations。\n';update('references/commands.md',t)
release=yaml.safe_load(get('references/release.yaml'));release.update(version='1.2.0',date='2026-12-06',changes=['研究项目简称统一为MP-TOMP（Multi-Physics Time-Optimal Motion Planning），正式中文论文题名不变。','取消预建空目录，按实际文件建父目录；简化章节、研究任务、汇报与插图源的路径。','导出及实验登记脚本按需建立日志和数据目录。']);update('references/release.yaml',yaml.safe_dump(release,allow_unicode=True,sort_keys=False))
update('assets/project_rules.md',(R/'AGENTS.md').read_text(encoding='utf-8-sig'))
print('Skill updated to 1.2.0; minimal initializer and on-demand script directories ready')

