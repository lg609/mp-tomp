---
title: "下载报告 V1.0"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# 下载报告 V1.0

|优先级|候选|已存全文|缺全文|纳入 BibTeX|待检索|
|---|---:|---:|---:|---:|---:|
|P0|10|6|4|10|0|
|P1|52|23|29|48|0|
|P2|113|35|78|107|0|
|合计|175|64|111|165|0|

版本按机构库标注或来源分类。出版稿 16 篇，接收稿 4 篇，投稿稿 8 篇，arXiv 稿 33 篇，版本待核 3 篇。publishedVersion 为来源标注出版稿，acceptedVersion 为接收稿，submittedVersion 为投稿稿，arXiv 按平台稿单列。未逐篇比对出版版。

缺失分组 未取得可验证全文 111 篇。网络错误、验证页、未定位开放副本和首页匹配失败分列于[人工清单](missing_papers.csv)与逐项 evidence。无法访问不等于付费。

## 专题覆盖

|专题|本地版本|资料入口|本地配套文件|
|---|---|---:|---:|
|[D05 TOPPRA](../study_packages/D05-TOPPRA/README.md)|arXiv|5|2|
|[D07 ThirdOrderTOPP](../study_packages/D07-ThirdOrderTOPP/README.md)|arXiv|2|1|
|[D10 PathAccurateOTG](../study_packages/D10-PathAccurateOTG/README.md)|acceptedVersion|2|0|
|[E01 RegenerativeDrive](../study_packages/E01-RegenerativeDrive/README.md)|arXiv|9|3|
|[E10 ConstantPowerLoad](../study_packages/E10-ConstantPowerLoad/README.md)|缺全文|2|0|
|[L14 MinimumTimeLMPC](../study_packages/L14-MinimumTimeLMPC/README.md)|arXiv|8|3|
|[L15 PredictiveSafetyFilter](../study_packages/L15-PredictiveSafetyFilter/README.md)|arXiv|7|1|
|[V05 TimeOptimalSmooth](../study_packages/V05-TimeOptimalSmooth/README.md)|缺全文|3|0|
|[V06 TimeVaryingShaping](../study_packages/V06-TimeVaryingShaping/README.md)|缺全文|5|1|
|[V11 PathReparameterization](../study_packages/V11-PathReparameterization/README.md)|缺全文|2|0|

入口包含待核线索。作者博客、讲义、学位论文、视频、代码提交和许可见[资源索引](resource_index.csv)。未运行第三方代码。已保存或复用的配套文件如下。

- [TIME-OPTIMAL MOTION PLANNING AND CONTROL-thesis-Hung.pdf](../papers/TIME-OPTIMAL%20MOTION%20PLANNING%20AND%20CONTROL-thesis-Hung.pdf)
- [D05_toppra_8a2a9252e4.zip](../study_packages/D05-TOPPRA/code/D05_toppra_8a2a9252e4.zip)
- [E01_Modeling1_366712aa.pdf](../study_packages/E01-RegenerativeDrive/supplementary/E01_Modeling1_366712aa.pdf)
- [E01_Trajectory_51047c5f.pdf](../study_packages/E01-RegenerativeDrive/supplementary/E01_Trajectory_51047c5f.pdf)
- [E01_regenrobotics_296d53364a.zip](../study_packages/E01-RegenerativeDrive/code/E01_regenrobotics_296d53364a.zip)
- [L14_LMPC_Thesis_3fb9bc78.pdf](../study_packages/L14-MinimumTimeLMPC/thesis/L14_LMPC_Thesis_3fb9bc78.pdf)
- [L14_ETH_82ade1b3.pdf](../study_packages/L14-MinimumTimeLMPC/supplementary/L14_ETH_82ade1b3.pdf)
- [L14_LMPC_506a2c40c6.zip](../study_packages/L14-MinimumTimeLMPC/code/L14_LMPC_506a2c40c6.zip)
- [L15_content_1b4479e9.pdf](../study_packages/L15-PredictiveSafetyFilter/thesis/L15_content_1b4479e9.pdf)
- [V06_78345_7c9652e6.pdf](../study_packages/V06-TimeVaryingShaping/supplementary/V06_78345_7c9652e6.pdf)

## 著录差异与后续阅读

- D03 的 KU Leuven 早稿题名不同，未作为目标全文。V09、L42、L70 按期刊版本区分同题会议稿。L30 采用 PMLR 书目页码，下载稿为篇内页码。
- D03 旧链接指向 V05，已按目标题名重查。
- V05 和 L14 的在线年为 2020，卷期年为 2021。主表按卷期年，原年份保留在快照。
- V11 的 OpenAlex 规范化首作者与 Crossref 不同，采用期刊 DOI 记录 Hexiong Li，SSRN 单列。

[映射复核清单](mapping_review.csv)保留旧链接和候选记录。[专利](../patents/V12.md)不计入分母。先用 D05 建立同路径基线，再用 D07、D10 检查三阶约束和轮廓误差。同步通过馆藏补 V05、V06、V11、E10，按[页码](slides_revision.md)修订。随后对照 E01、L14、L15 的能量、迭代可行性和回退假设。
