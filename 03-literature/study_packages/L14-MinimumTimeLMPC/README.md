---
title: "L14 MinimumTimeLMPC"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# L14 MinimumTimeLMPC



Minimum time learning model predictive control

Ugo Rosolia; Francesco Borrelli · International Journal of Robust and Nonlinear Control · 2021

[出版记录](https://doi.org/10.1002/rnc.5284) · [打开本地 PDF](../../papers/L-learning/L14_2021_rosolia_MinimumTimeLearningModelPredictiveControl_071ac057.pdf) arXiv · 著录交叉核对

## 精读与复现

第六章 6.5.3 / 6.5.5 / 6.6.5。 重复执行同一条搬运路径，能否利用上一次的安全轨迹缩短下一次的完成时间？

先读作者博客与学位论文 Time-Varying LMPC for Time Optimal Problems（PDF 第 57 页起），再对照预印本定理 1–4 的原问题、松弛问题和假设。重复同一路径，逐轮记录可行率、步数、终端误差和求解时间。

对照原汇报第 37–40 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

- [作者 Autonomy Talks：LMPC 理论与应用（相关讲座）](https://www.youtube.com/watch?v=6XXgmUAK-oU) · 平台标题和频道已核

- [作者报告列表](https://urosolia.github.io/talks/) · 可访问

- [作者博客：MPC Part II – Learning from data](https://urosolia.github.io/jekyll/update/2021/08/06/MPC-Part-II.html) · 可访问

- [作者软件及代码（LMPC / RacingLMPC，非本篇专属复现）](https://urosolia.github.io/software/) · 可访问

- [作者学位论文](https://urosolia.github.io/downloads/LMPC_Thesis.pdf) · 可访问 · [本地文件](thesis/L14_LMPC_Thesis_3fb9bc78.pdf)

- [作者 ETH 报告幻灯片](https://urosolia.github.io/presentations/ETH.pdf) · 可访问 · [本地文件](supplementary/L14_ETH_82ade1b3.pdf)

- [作者 LMPC 示例，核对适用算法](https://github.com/urosolia/LMPC) · 远端提交已核 · [本地文件](code/L14_LMPC_506a2c40c6.zip) · 506a2c40c641 · MIT

- [前序工作 L13](https://arxiv.org/abs/1609.01387) · 可访问

[视频记录](videos/video_index.md)

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [L13 Learning Model Predictive Control for Iterative Tasks: A Data-Driven Control Framework](../../papers/L-learning/L13_2018_rosolia_LearningModelPredictiveControlForIterative_8631d6c7.pdf)

- [L31 Learning MPC for iterative tasks: computationally efficient linear-system formulation](../../papers/L-learning/L31_2017_rosolia_LearningModelPredictiveControlForIterative_e444df04.pdf)
