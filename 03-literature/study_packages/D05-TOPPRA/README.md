---
title: "D05 TOPPRA"
created: 2026-12-07
updated: 2026-12-17
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# D05 TOPPRA



A New Approach to Time-Optimal Path Parameterization Based on Reachability Analysis

Hung Pham; Quang-Cuong Pham · IEEE Transactions on Robotics · 2018

[出版记录](https://doi.org/10.1109/tro.2018.2819195) · [打开本地 PDF](../../papers/D-dynamics/D05_2018_pham_ANewApproachToTimeOptimal_d6042acf.pdf) arXiv · 著录交叉核对

## 精读与复现

第三章 3.3.4 / 3.4.2 / 3.4.5。 为什么局部最快的加速度，不一定得到能够安全到达终点的最快轨迹？

先读 Hung 学位论文第 3 章（PDF 第 33 页起），再读预印本 II–IV、算法 1 和定理 2、3。固定路径及端点，逐次减半网格，记录时长、节点间最大越界和计算耗时。区分离散最优性与连续可行性。

对照原汇报第 5–8 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

- [作者学位论文，第三章](https://personal.ntu.edu.sg/cuong/docs/thesis-Hung.pdf) · 本地已有，远程待核 · [本地文件](../../papers/TIME-OPTIMAL%20MOTION%20PLANNING%20AND%20CONTROL-thesis-Hung.pdf)

- [作者主页](https://hungpham2511.github.io/) · 404，改用 TOPPRA 文档

- [相关 D14 ICRA 2018 Spotlight 视频（非本篇报告）](https://www.youtube.com/watch?v=o-p1EmpLIV8) · 平台题名与日期已核

- [作者官方 TOPPRA 文档（教程）](https://hungpham2511.github.io/toppra/) · 可访问

- [官方 Python/C++ 代码](https://github.com/hungpham2511/toppra) · 远端提交已核 · [本地文件](code/D05_toppra_8a2a9252e4.zip) · 8a2a9252e420 · MIT

[视频记录](videos/video_index.md)

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [D14 Time-Optimal Path Tracking via Reachability Analysis](../../papers/D-dynamics/D14_2018_pham_TimeOptimalPathTrackingViaReachability_56d6d33b.pdf)

- [D21 A General, Fast, and Robust Implementation of the Time-Optimal Path Parameterization Algorithm](../../papers/D-dynamics/D21_2014_pham_AGeneralFastAndRobustImplementation_07137ba6.pdf)
