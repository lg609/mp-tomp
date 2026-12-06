---
title: V1.1 文献待核验库
created: 2026-12-06
updated: 2026-12-06
type: summary
tags: [phd, dissertation, motion-planning]
sources: [01-thesis/论文思路/HANDOFF.md]
---

# V1.1 文献待核验库

已导入176条候选，按规范化题名和已匹配 DOI 去重，未发现可安全合并的完全重复条目。保留176个原编号，不能用这个数量声称172篇正式文献目标已完成。

- [完整候选映射](reference_candidates.csv)和[去重候选表](canonical_candidates.csv)。
- [动力学D](D-candidates.csv)34条，[振动V](V-candidates.csv)47条（含1条专利线索），[电气E](E-candidates.csv)22条，[学习L](L-candidates.csv)73条。
- [题名与来源冲突](metadata_conflicts.csv)88条，[统计](import_stats.json)，[分方向精读路线](../reading_notes/handoff-v1.1-literature.md)。

78条通过Crossref题名相似度不低于0.96的元数据匹配，补入作者、DOI、首次出版、online及print日期、期刊或会议。仍待人工确认文献身份与版本，未全文审读。其余98条不填写未经核准的作者或出版字段。88条的原DOI所指题名不同，另有9条搜索候选未达阈值及1条404。原链接在source_url、原DOI线索在source_doi_hint保留，错误链接不写入确认DOI列。元数据原始响应见metadata_cache，供复核。

D03题名为凸优化路径跟踪，原链接实际是V05的Time-optimal and Smooth Trajectory Planning for Robot Manipulators，不能按该DOI合并两条。V05的在线日期2020-08-05与纸刊2021-01不同；L14在线2020-10-22与纸刊2021-12不同。请选择适用版本著录，保留两种日期。

优先审读D07、D10、V05、V11、E01、L13、L14，随后核V12专利及电气/混杂可控域线索。已比对arXiv、DLR和出版社的关键条目页面，不能据此宣称全文已获或方法已验证。

[Crossref DOI元数据接口](https://api.crossref.org/works) · [D07原文入口](https://arxiv.org/abs/1609.05307) · [D10机构页](https://elib.dlr.de/101288/) · [V05出版页](https://link.springer.com/article/10.1007/s12555-019-0703-3) · [E01预印本](https://arxiv.org/abs/1804.00311) · [L13预印本](https://arxiv.org/abs/1609.01387)

全文状态按已有预印本、PDF或机构入口标记，均未自动下载与审读。元数据中的PDF链接可用性尚未逐个核对。本地现有PDF仅有图册与规范，未将其误作论文全文。正式引文须在作者、版本、出处、方法和关键结论均核验后单独晋级。原始表保存在交接目录和archive快照。

后续仅查询公开文献题名与DOI。已保存返回结果，限制并发避免限流。可重跑scripts/analysis/enrich_handoff_references.py后执行build_reference_candidates.py再人工复核。正式索引03-literature/reference_index.csv中的候选全部标为待核，不允许直接输出为论文参考文献。

[[handoff-tasks]] · [[motion-planning-home]]
