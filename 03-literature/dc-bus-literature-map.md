---
title: 直流母线电压约束规划文献入口
created: 2026-12-03
updated: 2026-12-03
type: summary
tags: [phd, motion-planning, literature-review]
sources: [../90-sources/motion-planning-discussion-2026-12-03.txt]
---

# 直流母线电压约束规划文献入口

从讨论第 2 节和第 5 节提取。按与当前问题的距离安排精读。公开摘要和书目足以建立阅读入口，具体算法、对照条件及研究空白需以全文证据和系统查新确认。

## P0｜离当前问题最近

1. **Li 等，Power-Aware Time Scaling Method for DC-bus Input Power Budgeting and Smoothing in Multi-Axis Systems。** SSRN 摘要说明其利用时间缩放做母线输入功率预算和平滑。优先核查功率的定义、是否显式积分母线电压或储能、是否建模供电恢复和制动模式、验证平台和数据。全文与四自由度数字孪生细节待回查。 [SSRN 预印本](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6274913)
2. **Khalaf 与 Richter，Trajectory Optimization of Robots with Regenerative Drive Systems。** 以超电容再生驱动系统的能量目标做轨迹优化，并在 PUMA 560 上验证。优先提取功率流测点、储能状态、目标函数、轨迹跟踪和对照协议。对应的正式版本为 IEEE T-RO 2020，引用量化结果时区分预印本和正式稿。 [作者预印本](https://arxiv.org/abs/1804.00311) · [正式版 DOI](https://doi.org/10.1109/TRO.2019.2923920)
3. **Pham 与 Pham，TOPP-RA。** 用路径离散上的可达集与可控集求解给定路径的时间参数化。重点读问题形式、状态与约束结构，以及支持低维区间传播的条件。之后再检查电气状态加入后哪些结构仍能复用。 [作者预印本](https://arxiv.org/abs/1707.07239)
4. **Mayo-Maldonado 等，Power shaping control of DC–DC converters with constant power loads。** 作为恒功率负载与变换器稳定性的入口。记录其供电拓扑、负载和控制模型，核查证明覆盖的运行点与假设，再与机器人轨迹可调节性联系。 [作者单位收录](https://biust.elsevierpure.com/en/publications/power-shaping-control-of-dcdc-converters-with-constant-power-load/)

## P1｜机械和电气模型基础

- **Hansen、Kotlarski 与 Ortmaier，Optimal motion planning for energy efficient multi-axis applications。** 从机器人动力学、损耗和公共母线能量交换入手研究能量节省，主要用仿真验证。可借鉴多轴功率合成和伺服损耗模型。 [作者机构条目与摘要](https://research.uni-hannover.de/en/publications/optimal-motion-planning-for-energy-efficient-multi-axis-applicati/)
- **Zhang、Zhang 与 Zou，Time-optimal and Smooth Trajectory Planning for Robot Manipulators。** 给定几何路径和关节力矩边界，使用输入整形处理平滑性与残余振动。对应博士框架的动力学与振动两项。 [出版社摘要](https://link.springer.com/article/10.1007/s12555-019-0703-3)
- **Vodovozov 与 Raud，机器人用电力电子变换器综述。** 用于确认典型供电与驱动拓扑，定位再生制动、能量回馈和母线储能的原始技术来源。 [综述全文](https://www.mdpi.com/1996-1073/18/10/2638)

## 查新记录应回答的问题

对每篇近邻记录论文版本、系统拓扑、供电限制、状态变量、优化目标、求解方法、可行性或稳定性保证、验证条件和原文位置。优先追查同时涉及机器人重定时、动态母线电压、再生后的供电恢复及真机验证的工作。结合已有功率时间缩放研究，先验证动态电压模型带来的可辨识收益，再评估研究空白与算法贡献。

[主线首页](../motion-planning-home.md) · [研究框架](../01-thesis/motion-planning-research-framework.md) · [证据卡模板](../../_templates/literature-evidence-template.md)
