---
title: "D10 PathAccurateOTG"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# D10 PathAccurateOTG



Path-Accurate Online Trajectory Generation for Jerk-Limited Industrial Robots

Friedrich Lange; Alin Albu-Schaffer · IEEE Robotics and Automation Letters · 2016

[出版记录](https://doi.org/10.1109/lra.2015.2506899) · [打开本地 PDF](../../papers/D-dynamics/D10_2016_lange_PathAccurateOnlineTrajectoryGenerationFor_1affac8d.pdf) acceptedVersion · 著录交叉核对

## 精读与复现

第三章 3.4.4 / 第四章 4.5.2 / 第七章 7.2.4。 在线降速或整形时，怎样避免机器人在曲线路径上切角或离开指定路径？

先看 DLR 演示，再读作者稿 III 的迭代生成、IV 的弧长插值和 V 的实验。对圆角折线路径分别做逐轴及标量降速，报告最大轮廓误差、加加速度和回溯耗时。

对照原汇报第 13–16 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

- [作者 RA-L 2016 配套视频（链接已列于 DLR，未播放）](https://elib.dlr.de/101288/2/ICRA2016_RA-L-3_HD.mp4) · 可访问

- [DLR 作者轨迹生成专题：方法对照、论文和视频](https://rmc.dlr.de/rm/en/staff/friedrich.lange/trajectory-generation) · 可访问

[视频记录](videos/video_index.md)

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [D20 Jerk-limited Real-time Trajectory Generation with Arbitrary Target States](../../papers/D-dynamics/D20_2021_berscheid_JerkLimitedRealTimeTrajectoryGeneration_6a91d1f5.pdf)

- [D11 Predictive joint trajectory scaling for manipulators with kinodynamic constraints](../../papers/D-dynamics/D11_2020_faroni_PredictiveJointTrajectoryScalingForManipulators_0e361ef6.pdf)
