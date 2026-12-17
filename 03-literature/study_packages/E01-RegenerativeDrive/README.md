---
title: "E01 RegenerativeDrive"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# E01 RegenerativeDrive



Trajectory Optimization of Robots With Regenerative Drive Systems: Numerical and Experimental Results

Poya Khalaf; Hanz Richter · IEEE Transactions on Robotics · 2020

[出版记录](https://doi.org/10.1109/tro.2019.2923920) · [打开本地 PDF](../../papers/E-electromechanical/E01_2020_khalaf_TrajectoryOptimizationOfRobotsWithRegenerative_6a6ba972.pdf) arXiv · 著录交叉核对

## 精读与复现

第五章 5.2.1–5.2.2 / 5.3.1 / 5.5.3。 如何把机器人关节的正负机械功率，转化为可用于轨迹规划的电气能量模型？

先读 Richter 建模和轨迹讲义，再读预印本 II–III 的功率与优化目标，最后对照 IV–V。按同一符号约定积分驱动和回馈功率，核算储能变化与损耗。另做母线电压下限检查，区分节能目标和最短时间目标。

对照原汇报第 29–32 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。

## 配套资料

下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。

- [Khalaf 博士学位论文（2019）](https://engagedscholarship.csuohio.edu/etdarchive/1125/) · 可访问

- [团队建模讲义](https://academic.csuohio.edu/richter-hanz/wp-content/uploads/sites/61/2023/02/Modeling1.pdf) · 可访问 · [本地文件](supplementary/E01_Modeling1_366712aa.pdf)

- [Khalaf 博士学位论文公开下载入口](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession_num=csu1552923998768344&disposition=inline) · 仅响应，内容待核

- [团队演示二](https://www.youtube.com/watch?v=DmRABfKjJDg) · 平台标题和频道已核

- [团队演示一](https://www.youtube.com/watch?v=z7B2AlWAXis) · 平台标题和频道已核

- [团队轨迹优化讲义](https://academic.csuohio.edu/richter-hanz/wp-content/uploads/sites/61/2023/02/Trajectory.pdf) · 可访问 · [本地文件](supplementary/E01_Trajectory_51047c5f.pdf)

- [团队演示三](https://www.youtube.com/watch?v=-wqAdJ92OIY) · 平台标题和频道已核

- [作者项目页列出的程序](https://github.com/csurowing/regenrobotics) · 远端提交已核 · [本地文件](code/E01_regenrobotics_296d53364a.zip) · 296d53364a46 · 未确认，禁止据此推断可再分发

- [Richter 作者课题页面：代码、Case 1–3 实验视频](https://academic.csuohio.edu/richter-hanz/control-and-optimization-of-robots-with-energy-regeneration/) · 可访问

[视频记录](videos/video_index.md)

## 待核事项

回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。

[资料状态与访问记录](../../download_reports/resource_index.csv) · [原阅读计划及验收要求](../../reading_plan/%E5%8D%9A%E5%A3%AB%E8%AE%BA%E6%96%87%E5%8F%82%E8%80%83%E6%96%87%E7%8C%AE%E9%98%85%E8%AF%BB%E8%AE%A1%E5%88%92%20V1.0.md) · [返回总索引](../../README.md)

## 延伸阅读

- [E11 Constant Power Loads (CPL) with Microgrids: Problem Definition, Stability Analysis and Compensation Techniques](../../papers/E-electromechanical/E11_2017_alnussairi_ConstantPowerLoadsCplWithMicrogrids_4e2d9012.pdf)

- [E13 Active stabilization methods of electric power systems with constant power loads: a review](../../papers/E-electromechanical/E13_2014_wu_ActiveStabilizationMethodsOfElectricPower_55ffef01.pdf)
