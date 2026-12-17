---
title: "V11 PathReparameterization"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# V11 PathReparameterization



Trajectory generation for NURBS toolpath via reparameterization function with low residual vibration

Hexiong Li; Xin Jiang; Yifei Hu; Yizhang Luo · Mechanical Systems and Signal Processing · 2026

[出版记录](https://doi.org/10.1016/j.ymssp.2026.114670) · 待获取，见人工清单  · 著录交叉核对

## 精读与复现

第四章 4.4.1 / 4.5.2 / 4.6.5。 低残振轨迹是否必须先生成最快轨迹再滤波？能否直接优化时间参数而不改变几何路径？

先核对 SSRN 稿与期刊稿的作者、版本和符号，再提取重参数化函数、单调性及端点约束。固定 NURBS 曲线和插补周期，对比轮廓误差、残振与节拍。核对机床进给约束迁移至机器人时缺少哪些动力学项。

对照原汇报第 25–28 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

- [作者 SSRN 预印本入口（本轮打开受限）](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6499393) · 待核

- [出版社摘要入口](https://www.sciencedirect.com/science/article/abs/pii/S0888327026008277) · 待核

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [V05 Time-Optimal and Smooth Trajectory Planning for Robot Manipulators](../V05-TimeOptimalSmooth/README.md)

- [V06 Vibration control of industrial robot arms by multi-mode time-varying input shaping](../V06-TimeVaryingShaping/README.md)
