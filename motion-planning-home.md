---
title: MP-TOMP 博士论文工作台
created: 2026-12-03
updated: 2026-12-17
type: dashboard
tags: [phd, dissertation, motion-planning]
sources: [01-thesis/论文思路/HANDOFF.md, 01-thesis/论文思路/博士论文思路.md]
---

# MP-TOMP 博士论文工作台

**MP-TOMP — Multi-Physics Time-Optimal Motion Planning**

论文题目《协作机器人多物理约束时间最优运动规划方法研究》。第三至第六章研究四项方法，第七章联合验证。研究计划单列结论，作者 Word 将结论编号为第八章，审阅稿沿用作者编号。研究方案及拟创新均待验证。

## 常用文件

|要做什么|直接打开|
|---|---|
|查三阶 TOPP|[源码审查、模型测试和 ARAL 文件计划](04-methods/topp3/topp3-review.md)|
|审阅本次增补|[Word V0.3 · 待确认](01-thesis/drafts/博士学位论文_多物理约束时间最优运动规划_V0.3.docx) · [现有算法、接口与不足](04-methods/aral-topp-review.md)|
|作者确认的主稿|[Word V0.2](01-thesis/drafts/博士学位论文_多物理约束时间最优运动规划_V0.2.docx)|
|看整体思路|[研究思路 V1.1](01-thesis/论文思路/博士论文思路.md)|
|看下一步任务|[研究任务清单](01-thesis/research-tasks.md)|
|查文献|[待核文献库](03-literature/pending/README.md)|
|找图片|[图片索引](figures/figure_index.csv) · [图册](figures/pdf/博士论文插图合集_矢量版.pdf)|
|找汇报|[研究框架PPT](01-thesis/presentations/博士论文研究框架与核心思路_V0.2.pptx)|

## 分章研究材料

[第二章 · 统一理论](01-thesis/chapters/ch02-theory.md) · [第三章 · 动力学](01-thesis/chapters/ch03-dynamics.md) · [第四章 · 保路径整形与振动](01-thesis/chapters/ch04-vibration.md) · [第五章 · 电气动态可行域](01-thesis/chapters/ch05-electrical.md) · [第六章 · 鲁棒学习](01-thesis/chapters/ch06-robust-learning.md) · [第七章 · 联合验证](01-thesis/chapters/ch07-integration.md)

现有规划接口已完成静态梳理。近期先用同一条复合路径回放网格、平滑、缩放和周期插补，再补三阶路径导数、模态数据与供电支路同步测量。第四章先做固定权重标量整形基线，第五章先核能量平衡与切换模型。所有性能结论需独立验证。

## 规则与历史

[项目规则](AGENTS.md) · [目录说明](README.md) · [实验验证矩阵](05-experiments/handoff-validation-matrix.md) · [交接说明](01-thesis/论文思路/HANDOFF.md) · [改动记录](CHANGELOG.md)

[[research-tasks]] · [[handoff-comparison]]

- [文献库与十篇核心资料包](03-literature/README.md) · [下载及核验报告](03-literature/download_reports/download_report_V1.0.md)

## 2026-12-17 构型自适应 Jerk 和稳定到位

[Word 章节增量稿](01-thesis/chapters/构型自适应Jerk约束_章节增量修订稿_V0.1.docx) · [版本与证据核查](01-thesis/revisions/jerk-integration.md) · [DYN/VIB 待验证方案](05-experiments/jerk-validation-plan.md)。配置指定 V0.2 可从 3e70d77 读取，工作树现有 V0.3 为审阅副本。未替换主稿。
