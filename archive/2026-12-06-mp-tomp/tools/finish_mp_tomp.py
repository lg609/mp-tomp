from pathlib import Path
import yaml,csv,hashlib,json,subprocess,re
R=Path.cwd();T='2026-12-06';A=R/'archive/2026-12-06-mp-tomp'
def save(p,t):
 p=R/p;p.write_text(t.rstrip()+'\n',encoding='utf-8',newline='\n')
fm='---\ntitle: MP-TOMP 博士论文工作台\ncreated: 2026-12-03\nupdated: '+T+'\ntype: dashboard\ntags: [phd, dissertation, motion-planning]\nsources: [01-thesis/论文思路/HANDOFF.md, 01-thesis/论文思路/博士论文思路.md]\n---\n\n'
save('motion-planning-home.md',fm+'''# MP-TOMP 博士论文工作台

**MP-TOMP — Multi-Physics Time-Optimal Motion Planning**

论文题目《协作机器人多物理约束时间最优运动规划方法研究》。七章正文加独立结论，第三至第六章研究四项方法，第七章联合验证。研究方案及拟创新均待验证。

## 常用文件

|要做什么|直接打开|
|---|---|
|写论文|[Word V0.2](01-thesis/drafts/MP-TOMP_博士学位论文_V0.2.docx)|
|看整体思路|[研究思路 V1.1](01-thesis/论文思路/博士论文思路.md)|
|看下一步任务|[研究任务清单](01-thesis/research-tasks.md)|
|查文献|[待核文献库](03-literature/pending/README.md)|
|找图片|[图片索引](figures/figure_index.csv) · [图册](figures/pdf/博士论文插图合集_矢量版.pdf)|
|找汇报|[研究框架PPT](01-thesis/presentations/博士论文研究框架与核心思路_V0.1.pptx)|

## 分章研究材料

[第二章 · 统一理论](01-thesis/chapters/ch02-theory.md) · [第三章 · 动力学](01-thesis/chapters/ch03-dynamics.md) · [第四章 · 保路径整形与振动](01-thesis/chapters/ch04-vibration.md) · [第五章 · 电气动态可行域](01-thesis/chapters/ch05-electrical.md) · [第六章 · 鲁棒学习](01-thesis/chapters/ch06-robust-learning.md) · [第七章 · 联合验证](01-thesis/chapters/ch07-integration.md)

近期先补路径导数及规划器接口、模态与整形数据、电源/制动拓扑及同步支路测量。第四章先做固定权重标量整形基线，第五章先核能量平衡与切换模型。所有性能结论需独立验证。

## 规则与历史

[项目规则](AGENTS.md) · [目录说明](README.md) · [实验验证矩阵](05-experiments/handoff-validation-matrix.md) · [交接说明](01-thesis/论文思路/HANDOFF.md) · [改动记录](CHANGELOG.md)

[[research-tasks]] · [[handoff-comparison]]
''')
save('README.md','''# MP-TOMP

**Multi-Physics Time-Optimal Motion Planning**

日常从 [博士论文工作台](motion-planning-home.md) 开始。正式中文题名《协作机器人多物理约束时间最优运动规划方法研究》。

|目录|放什么|
|---|---|
|01-thesis|论文、思路、分章材料、任务与已有汇报|
|03-literature|文献调研、待核验库及索引|
|04-methods|模型和算法材料|
|05-experiments|已有实验方案及未来实测资料|
|figures|已有插图与可编辑源|
|90-sources|学校规范和外部原始资料|
|archive|历史版本与维护记录，日常无需翻阅|
|config|项目配置|
|scripts|实际使用的维护脚本|

**没有材料就不建文件夹。** 单份章节材料直接放在chapters内；同类文件数量增加、确有分类需要时再建子目录。原始资料、历史记录和现行材料分别从工作台链接进入，不预建未来课题、投稿和实验目录。

[Word V0.2](01-thesis/drafts/MP-TOMP_博士学位论文_V0.2.docx) · [研究任务](01-thesis/research-tasks.md) · [目录调整记录](archive/2026-12-06-mp-tomp/summary.md)

[[motion-planning-home]] · [[research-tasks]]
''')
for p in R.rglob('*.md'):
 if any(x in p.relative_to(R).parts for x in ('archive','.agents','.git','.thesis-venv','.workflow-tests','phd-thesis-workflow-chatgpt-web')):continue
 t=p.read_text(encoding='utf-8-sig');u=t.replace('[[handoff-tasks]]','[[research-tasks]]')
 if u!=t:save(p.relative_to(R),u)
summary='''# MP-TOMP 目录与名称更新

2026-12-06，工程版本V1.2-local，技能版本1.2.0。

项目简称MP-TOMP，英文全称Multi-Physics Time-Optimal Motion Planning，正式中文论文题名保持不变。更新当前研究思路、分章材料、模型说明、配置、技能和首页。

移除51个空目录，合并21个文件的位置，12个可见顶级目录缩减至9个。章节材料直接放chapters，任务清单直接放01-thesis，汇报移入01-thesis/presentations，维护记录归archive。移动映射见moves.json，空目录列表见removed-empty-directories.json，原始文本和Git状态在本目录保留。

Word另存MP-TOMP_博士学位论文_V0.2.docx，修改既定中文题名、采用已记录的候选英文题名，并在中英文摘要补入简称定义。仅改word/document.xml，其余OOXML部件保持一致。原V0.1保留。两版均用本机Word渲染为56页；已逐页查看预览。目录域尚未更新及历史第八章结论等原稿问题仍保留，这一版不作为与新三级目录完全一致的定稿。

初始化脚本取消预建空目录。导出脚本和实验登记脚本在真正执行时建立输出日志和原始数据父目录。技能格式与两项离线回归通过。实际新建测试工程未出现空目录。

网页旧发行包作为历史快照保留，本轮未重新发布。没有执行git提交或推送，用户未提交内容在整理前已保存快照。项目根目录名称保持原路径，避免影响外部链接。
'''
save('archive/2026-12-06-mp-tomp/summary.md',summary)
with (R/'CHANGELOG.md').open('a',encoding='utf-8') as f:f.write('\n- 2026-12-06 V1.2-local：项目简称MP-TOMP；精简51个空目录并合并21个文件位置；生成Word V0.2，更新研究材料和导航；技能1.2.0取消预建目录。详见archive/2026-12-06-mp-tomp/summary.md。\n')
# Refresh material paths/hashes and register the revised manuscript.
p=R/'90-sources/material_index.csv'
with p.open(encoding='utf-8-sig',newline='') as f:rd=csv.DictReader(f);fields=rd.fieldnames;rows=list(rd)
for row in rows:
 q=R/row['source_file']
 if q.is_file():row['sha256']=hashlib.sha256(q.read_bytes()).hexdigest()
rel='01-thesis/drafts/MP-TOMP_博士学位论文_V0.2.docx'
rows.append(dict(id='mp-tomp-docx-v02',origin='V0.1局部修订',source_file=rel,sha256=hashlib.sha256((R/rel).read_bytes()).hexdigest(),version='V0.2',chapter='全稿',disclosure='本地使用，公开前审核',notes='题名及简称更新；目录与历史结构仍待统一'))
with p.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fields);w.writeheader();w.writerows(rows)
p=R.parent/'index.md';t=p.read_text(encoding='utf-8-sig');t=t.replace('[协作机器人多物理约束时间最优运动规划方法研究]','[MP-TOMP · 协作机器人多物理约束时间最优运动规划方法研究]');t+='\n\n- MP-TOMP现行入口为 [研究工作台]('+R.name+'/motion-planning-home.md)，日常文件按需分类，不预建空目录。\n';p.write_text(t,encoding='utf-8')
p=R.parent/'log.md'
with p.open('a',encoding='utf-8') as f:f.write('\n\n## [2026-12-06] MP-TOMP 项目简称与目录精简\n\n统一项目英文全称，清除51个空目录并合并21个文件位置，重建工作台和路径引用，更新Word V0.2与技能按需建目录规则。历史资料保留。\n')
print('Navigation, name, manuscript pointer and material index updated')
