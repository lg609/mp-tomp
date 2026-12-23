---
title: "V06 TimeVaryingShaping"
created: 2026-12-07
updated: 2026-12-17
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# V06 TimeVaryingShaping



Vibration control of industrial robot arms by multi-mode time-varying input shaping

Dan Kielsholm Thomsen; Rune Søe-Knudsen; Ole Balling; Xuping Zhang · Mechanism and Machine Theory · 2021

[出版记录](https://doi.org/10.1016/j.mechmachtheory.2020.104072) · [本地刊版](../../papers/V-vibration/Vibration%20Control%20of%20Industrial%20Robot%20Arms%20by%20Multi-Mode%20Time-Varying%20Input%20Shaping%20pdf.pdf)，仅核首页及摘要  · 著录交叉核对

## 精读与复现

第四章 4.2.3 / 4.3.3–4.3.4 / 4.5.3。 同一台机械臂从收拢到伸展，固有频率改变时，固定频率整形器还有效吗？

从 2019 年前序研究入手，再核对目标论文的模态辨识、时变更新、延迟离散化与实验工况。留出独立构型，对比固定整形与时变整形，分别记录过程峰值、终端残振和附加延迟。

对照原汇报第 21–24 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

- [Aarhus 机器人振动研究项目](https://mpe.au.dk/en/research/examples-of-research-projects/vibration-analysis-and-control-of-ur-robot-manipulators-with-the-consideration-of-link-and-joint-flexibility) · 可访问

- [Aarhus University 作者机构入口](https://pure.au.dk/portal/en/publications/vibration-control-of-industrial-robot-arms-by-multi-mode-time-var/) · 可访问

- [同组：构型相关三段输入整形](https://pure.au.dk/portal/en/publications/generating-vibration-free-rest-to-rest-trajectories-for-configura/) · 可访问

- [同组早期公开论文：UR Robots 时变整形（2019）](https://www.scitepress.org/PublishedPapers/2019/78345/pdf/index.html) · 已有同站 2019 会议 PDF，非 V06 正文

- [2019 前序会议论文 PDF](https://www.scitepress.org/Papers/2019/78345/78345.pdf) · 可访问 · [本地文件](supplementary/V06_78345_7c9652e6.pdf)

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [V05 Time-Optimal and Smooth Trajectory Planning for Robot Manipulators](../V05-TimeOptimalSmooth/README.md)

- [V33 Time-optimal pick-and-throw S-curve trajectories for fast parallel robots](../../papers/V-vibration/V33_2022_hassan_TimeOptimalPickAndThrowS_989d8e50.pdf)
