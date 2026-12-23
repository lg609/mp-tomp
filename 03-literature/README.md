---
title: "博士论文文献库"
created: 2026-12-07
updated: 2026-12-17
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# 博士论文文献库

按第三至六章组织。保留原长编号，阅读时使用 ref_id。V12 单列为[专利线索](patents/V12.md)。

[主索引](reference_index.csv) · [正式著录](references.bib) · [阅读入口](download_reports/reading_index.md) · [下载报告](download_reports/download_report_V1.0.md) · [人工清单](download_reports/missing_papers.csv) · [核验报告](download_reports/verification_report.md) · [汇报修订页](download_reports/slides_revision.md)

|优先级|候选|已存全文|缺全文|纳入 BibTeX|待检索|
|---|---:|---:|---:|---:|---:|
|P0|10|7|3|10|0|
|P1|52|23|29|48|0|
|P2|113|35|78|107|0|
|合计|175|65|110|165|0|

## 核心精读

|专题|本地版本|资料入口|本地配套文件|
|---|---|---:|---:|
|[D05 TOPPRA](study_packages/D05-TOPPRA/README.md)|arXiv|5|2|
|[D07 ThirdOrderTOPP](study_packages/D07-ThirdOrderTOPP/README.md)|arXiv|2|1|
|[D10 PathAccurateOTG](study_packages/D10-PathAccurateOTG/README.md)|acceptedVersion|2|0|
|[E01 RegenerativeDrive](study_packages/E01-RegenerativeDrive/README.md)|arXiv|9|3|
|[E10 ConstantPowerLoad](study_packages/E10-ConstantPowerLoad/README.md)|缺全文|2|0|
|[L14 MinimumTimeLMPC](study_packages/L14-MinimumTimeLMPC/README.md)|arXiv|8|3|
|[L15 PredictiveSafetyFilter](study_packages/L15-PredictiveSafetyFilter/README.md)|arXiv|7|1|
|[V05 TimeOptimalSmooth](study_packages/V05-TimeOptimalSmooth/README.md)|缺全文|3|0|
|[V06 TimeVaryingShaping](study_packages/V06-TimeVaryingShaping/README.md)|本地刊版|5|1|
|[V11 PathReparameterization](study_packages/V11-PathReparameterization/README.md)|缺全文|2|0|

## 维护

路径相对于本目录，旧 source_file 仍相对于项目根目录。original_record 保存原字段快照，notes 保留历史判断。以 metadata_status、download_status、reading_status、fulltext_review、cited 分别记录著录、获取、阅读、逐式核验、引用。空值表示未知。正式引用前应复核原文与学校格式。

从工程根目录执行以下命令。抓取逐条写入 evidence，生成目录时同步 CSV、BibTeX 和报告。可用 --ids D05 D07 指定编号，去掉 --dry-run 实际下载。已校验文件自动跳过。失败记录保留访问历史，新增公开入口写入 reading_plan/fulltext_overrides.json。先备份手工修改，生成页会重建，个人阅读笔记仅首次创建。

~~~powershell
.thesis-venv/Scripts/python.exe scripts/analysis/literature_fetch.py --priority P0 --dry-run
.thesis-venv/Scripts/python.exe scripts/analysis/literature_fetch.py --priority P1 --failed
.thesis-venv/Scripts/python.exe scripts/analysis/literature_resources.py
.thesis-venv/Scripts/python.exe scripts/analysis/literature_catalog.py
.thesis-venv/Scripts/python.exe scripts/validation/validate_literature.py
~~~

代码归档脚本 literature_code.py 单独运行，仅查询公开提交并保存 ZIP。未经许可核验请勿分发。论文、学习资料和原始汇报由本地独立备份。

## 2026-12-17 构型自适应 Jerk 增量

以上统计沿用 V1.0 阅读计划。主索引另收 D35（本地授权刊版）与 D36（TODO 全文），共 178 条。D07、D30 复用既有编号。[核对范围及实验口径](../01-thesis/revisions/jerk-integration.md)。
