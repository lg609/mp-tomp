---
title: "L15 PredictiveSafetyFilter"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# L15 PredictiveSafetyFilter



A predictive safety filter for learning-based control of constrained nonlinear dynamical systems

Kim Peter Wabersich; Melanie N. Zeilinger · Automatica · 2021

[出版记录](https://doi.org/10.1016/j.automatica.2021.109597) · [打开本地 PDF](../../papers/L-learning/L15_2021_wabersich_APredictiveSafetyFilterForLearning_f1604802.pdf) arXiv · 著录交叉核对

## 精读与复现

第六章 6.4.3–6.4.4 / 6.5.4–6.5.5。 当学习模型提出一个更快的运动指令时，如何确认它未来仍然满足振动、电压和机械约束？

先看 L4DC 教程入口，再对照预印本算法 1、2 与定理 4.6 的假设。注入模型偏差，记录候选输入、修正量、约束裕量、回退次数和延迟。分开检验性能改善与约束保证。

对照原汇报第 41–44 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

学位论文目录已核。先读导论中预测安全过滤部分，再读 Part A 的 P3（印刷页 101 起），与独立论文对照。

- [作者博士论文：Predictive Mechanisms for Safe Learning in Control Systems](https://www.research-collection.ethz.ch/items/92add7de-83ea-4800-bf7c-da72f3f7f9f0) · 落地页访问失败，已由 ETH 公开附件取得学位论文

- [L4DC 2024 安全过滤 Tutorial（含作者）](https://l4dc.site.ox.ac.uk/tutorials) · 可访问

- [作者 Autonomy Talks 安全过滤讲座](https://www.youtube.com/watch?v=myqd3Ggmemk) · 平台题名、报告人与日期已核

- [ETH 学位论文公开附件查询](https://www.research-collection.ethz.ch/server/api/core/items/92add7de-83ea-4800-bf7c-da72f3f7f9f0/bundles) · 仅响应，内容待核

- [作者主页](https://www.kimpeter.de/) · 可访问

- [ETH 报告资料，核对内容](https://ethz.ch/content/dam/ethz/special-interest/mavt/dynamic-systems-n-control/idsc-dam/Research_Frazzoli/TuesdayTalks/wabersich.pdf) · 待核

- [作者博士学位论文全文](https://www.research-collection.ethz.ch/server/api/core/bitstreams/e24c93eb-7ccc-43d6-b4e0-016c65f60c55/content) · 可访问 · [本地文件](thesis/L15_content_1b4479e9.pdf)

[视频记录](videos/video_index.md)

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [L23 Safety Filters for Learning-Based Control: A Unified View](../../papers/L-learning/L23_2024_hsu_TheSafetyFilterAUnifiedView_9c3f859f.pdf)

- [L14 Minimum Time Learning Model Predictive Control](../../papers/L-learning/L14_2021_rosolia_MinimumTimeLearningModelPredictiveControl_071ac057.pdf)
