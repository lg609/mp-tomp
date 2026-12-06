from pathlib import Path
import re,csv,json,os,hashlib
R=Path.cwd();T='2026-12-06'
def read(p):return (R/p).read_text(encoding='utf-8-sig')
def save(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.rstrip()+'\n',encoding='utf-8',newline='\n')
def page(p,title,body,typ='dashboard'):
 save(p,f'---\ntitle: {title}\ncreated: {T}\nupdated: {T}\ntype: {typ}\ntags: [phd, dissertation, motion-planning]\nsources: [01-thesis/论文思路/HANDOFF.md, 01-thesis/论文思路/博士论文思路.md]\n---\n\n# {title}\n\n'+body)
body='''当前论文题名已确定。研究按原思路框架组织，V1.1 交接稿是本轮研究方案增量。七章正文加独立结论，四项方法和联合验证结构保持不变。所有拟创新、理论命题及实机性能均待验证。

## 从这里继续

- [V1.1研究思路](01-thesis/论文思路/博士论文思路.md) · [原稿候选](01-thesis/论文思路/博士论文思路_2.md) · [交接说明](01-thesis/论文思路/HANDOFF.md)
- [原稿与修订版比较](01-thesis/revisions/handoff-comparison.md) · [本次整理报告](research/meeting_notes/handoff-import-report.md)
- [24项研究任务](research/experiment_tasks/handoff-tasks.md) · [分章仿真与实机验证](05-experiments/protocols/handoff-validation-matrix.md)
- [文献待核验库](03-literature/pending/README.md) · [完整候选映射](03-literature/pending/reference_candidates.csv)
- [插图索引](figures/figure_index.csv) · [科研工作流](.agents/skills/phd-thesis-workflow/SKILL.md)

## 统一问题与章节

在给定路径、初始机械与电气状态、负载、精度和硬件边界下，求解最短有效作业时间。分别记录运动、等待和总周期。瞬时输入可行不等于全过程或终端可行。方法比较须使用相同边界、精度和成功判据。

|章节|作用|本轮材料|
|---|---|---|
|一 绪论|背景、现状、科学问题和技术路线|[原稿目录](01-thesis/论文思路/博士论文思路_2.md)|
|二 统一建模与理论|统一状态、输入域、轨迹域及可控域|[统一理论材料](01-thesis/chapters/ch02_theoretical_foundation/handoff-v1.1.md)|
|三 动力学|高阶TOPP、在线缩放、接口与奇异点|[动力学材料](01-thesis/chapters/ch03_dynamics/handoff-v1.1.md)|
|四 结构振动|保路径进度整形及最短稳定到位|[振动研究材料](01-thesis/chapters/ch04_vibration/handoff-v1.1.md)|
|五 机电耦合|电源、制动、母线储能及电气动态可行域|[电气研究材料](01-thesis/chapters/ch05_electromechanical/handoff-v1.1.md)|
|六 鲁棒自适应|参数漂移、误差校准、模型更新与回退|[鲁棒研究材料](01-thesis/chapters/ch06_learning_robust/handoff-v1.1.md)|
|七 集成与工程|联合约束、对照、消融及跨配置验证|[综合材料](01-thesis/chapters/ch07_system_integration/handoff-v1.1.md)|
|独立结论|已完成工作、贡献与局限|待研究完成后形成|

## 下一步重点

第四章先验证固定非负权重的标量进度整形，再用曲线路径及时变模态构建增广时间域优化。分别检查几何指令、跟踪误差、残振和高阶机械约束。

第五章先统一功率方向、支路测点、供电与制动模式及初始能量。用小规模模型构建保守可控域参考解，获得同步数据后检验电压预测。不得把电压异常时序当作根因证明。

文献优先复核 D07、D10、V05、V11、E01、L13、L14。D03存在题名与链接不匹配。候选库未经全文审读，不用于直接生成正式参考文献。

## 工程入口

[Word历史草稿](01-thesis/drafts/博士学位论文_多物理约束时间最优运动规划_V0.1.docx) · [研究框架汇报](presentations/research_framework/博士论文研究框架与核心思路_V0.1.pptx) · [可编辑插图源](figures/source/pptx/论文插图_可编辑源图.pptx) · [插图合集](figures/pdf/atlas/博士论文插图合集_矢量版.pdf)

[旧电气模型](04-methods/dc-bus-model-and-constraints.md) · [原实验计划](05-experiments/dc-bus-validation-plan.md) · [研究溯源](90-sources/research-audit-2026-11-12.md) · [工程版本记录](CHANGELOG.md)

[[handoff-tasks]] · [[handoff-comparison]]
'''
page('motion-planning-home.md','协作机器人多物理约束时间最优运动规划方法研究',body)
page('README.md','博士论文工程','''[研究首页](motion-planning-home.md)是当前工作入口。[项目规则](AGENTS.md)和[运行配置](config/thesis_config.yaml)供本地执行使用。

|目录|内容|
|---|---|
|01-thesis|保留交接原稿、分章材料、修订差异、Word草稿|
|03-literature|文献调研及待核验候选库，正式引文仍需审读|
|04-methods|模型及规划算法材料|
|05-experiments|方案、原始与处理数据、实验元数据|
|figures|15张插图的统一格式文件、可编辑源和索引|
|presentations|研究框架及后续学术汇报|
|research|计划、研究任务、整理报告和校验记录|
|90-sources|原始讨论、学校规范、历史网页版资料快照|
|archive|整理前文本、哈希清单与Git初态|
|scripts|文献元数据核对、导入和检查脚本|
|config|题名、研究来源、目录映射与绘图配置|

[任务清单](research/experiment_tasks/handoff-tasks.md) · [资料索引](90-sources/material_index.csv) · [图片索引](figures/figure_index.csv) · [文献库](03-literature/pending/README.md)

网页版发行快照保存在 [历史资料包](90-sources/phd-thesis-workflow-chatgpt-web/chatgpt_web/SETUP.md)，该快照尚未加入本轮V1.1研究增量。生成新发行包时按本地技能同步流程重新审查，避免上传交接包中的内部参数和硬件材料。

[[motion-planning-home]] · [[handoff-tasks]]
''')
# Correct inherited broken platform image now that local source is available.
p='01-thesis/论文思路/博士论文思路_2.md';save(p,read(p).replace('90-sources/四类实验平台.png','../../90-sources/四类实验平台.png'))
p='AGENTS.md';save(p,read(p).replace('研究以《思路1.md》为主','研究保留原思路框架，来源见 config/thesis_config.yaml，当前 V1.1 增量在 01-thesis/论文思路/博士论文思路.md'))
# Index all newly created knowledge pages from parent Wiki index.
ps=[p.relative_to(R).as_posix() for p in R.glob('01-thesis/chapters/*/handoff-v1.1.md')]+['01-thesis/revisions/handoff-comparison.md','03-literature/reading_notes/handoff-v1.1-literature.md','03-literature/pending/README.md','05-experiments/protocols/handoff-validation-matrix.md','research/experiment_tasks/handoff-tasks.md','research/meeting_notes/handoff-import-report.md']
parent=R.parent/'index.md';t=parent.read_text(encoding='utf-8-sig');header='## 2026-12-06 科研交接资料入口'
if header not in t:t+='\n\n'+header+'\n\n'+'\n'.join('- ['+p+']('+R.name+'/'+p+')' for p in ps)+'\n'
parent.write_text(t,encoding='utf-8')
log=R.parent/'log.md';t=log.read_text(encoding='utf-8-sig');t+='\n\n## [2026-12-06] 整理博士论文V1.1交接材料\n\n保留导入原稿、Git初态及整理前哈希清单；将图片归入统一图库，分章整理研究方案、导入待核文献并重建首页。新增理论、硬件、实验与算法待办，未产出实机结果或完成理论证明。详见论文工程的整理报告。\n';log.write_text(t,encoding='utf-8')
print('Home and directory navigation rebuilt')
