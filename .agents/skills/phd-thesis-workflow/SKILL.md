---
name: phd-thesis-workflow
description: 用于北航机械专业博士的协作机器人多物理约束时间最优运动规划论文。涉及该论文的科研绘图、PPT 与插图导出、实验登记与数据分析、理论推导、文献检索下载、按编号论文精读及配套PPT、Word 写作、进度及 Git 维护时默认使用。其他独立课题仅在明确指定时使用。
---

# MP-TOMP 博士论文科研工作流

项目简称 MP-TOMP，英文全称 Multi-Physics Time-Optimal Motion Planning。中文论文题名《协作机器人多物理约束时间最优运动规划方法研究》。版本及变更见 references/release.yaml。研究基线及当前修订路径以 config/thesis_config.yaml 为准（原框架不变，导入的 V1.1 仅为研究方案增量），结合 references/research.md。按七章正文加独立结论组织。论文和科研图遵循北航规范。仅在项目独立 Git 根目录执行版本操作。

目录按需创建，有实际文件时才建父目录。章节材料直接存于 01-thesis/chapters，任务清单位于 01-thesis/research-tasks.md。

1. 从目标工程读取 AGENTS.md 和 config/thesis_config.yaml。默认工程为本技能所在论文目录。另一个工程须明确指定。核查已有文件、Git 状态、权限和证据来源。保护未提交改动。严禁擅自外传、提交、推送、覆盖原件或更改既定规范。
2. 围绕动态运动能力表征、动态可行域和时间最优求解，说明路径、状态、目标时间定义、约束、假设、验证与适用边界。区分计划、理论、算例、仿真和实测。缺证据写 TODO，Word 草稿优先红字。读取 references/integrity.md。
3. 按任务只读所需模块。冲突以对应交付物的有效规范为准。学校 PDF 与项目约定分开记录。采用统一中文题名和配置记录的基线第六部分目录，待决项见 references/decisions.md。只在明确要求下改论文正文。
4. 在工程根目录用独立环境 Python 调用本技能 scripts 下的命令，先看 --help。详细命令、依赖和故障处理见 references/commands.md，本机验收见 references/verification.md。项目 config 是运行配置，assets 只用于初始化。复用现有脚本时记录输入、参数及版本。
5. 核验输出并交付路径、版本、证据、限制、待核项。重要变更追加 CHANGELOG.md。涉及知识库时同步上级 SCHEMA.md 要求的索引和日志。未检查的项目不可标为通过。

|任务|读取 references 下的模块|执行|
|---|---|---|
|论文、图表、公式、引文|beihang.md|核原文及模板，按需调用文档技能，检查域、分页和交叉引用|
|科研图、答辩、技术路线|figures.md、beihang.md|先审物理逻辑，再制作可编辑汇报版与独立论文版|
|批量导出、索引|export.md、quality.md、commands.md|export_figures.py → validate_figures.py → 人工看图 → update_figure_index.py|
|实验和比较|experiments.md|register_experiment.py、audit_samples.py，审查时间轴、单位和基线，再统计和绘图|
|文献检索、下载、著录与作者资料|literature.md、collaboration.md、project.md|复用工程 literature_* 脚本，核来源、去重、登记版本与失败|
|精读D05、精读V06或其他编号|paper-reading.md、literature.md、integrity.md|精确定位索引与全文，按 assets/paper-reading-template.md 生成中文报告；需要PPT时读取图形和演示模块|
|导入、进度、版本|collaboration.md、project.md|核来源、保留历史、登记并报告|
|生成或更新网页版资料包|sync.md、release.yaml|先审查脱敏预览，再运行 build_web.py 发布并校验|
|新建或补齐工程|project.md|init_thesis_project.py 只补缺，不迁移|

例：“把第 3、5 页做成论文图”先确认实际页面、图名与证据，裁去标题后逐图导出并看预览。“分析母线日志”先核电流测点、符号、真实刷新周期和时钟，再讨论能量平衡，不凭欠压时序断言根因。

“精读 + 文献编号”直接进入 references/paper-reading.md。先用 scripts/prepare_reading.py 查本地全文、哈希、配套资料及已有报告，再实际阅读原文。全文缺失或证据有限时交付注明范围的导读与待核表。使用说明见 references/commands.md 的文献与精读部分。
