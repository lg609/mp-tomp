---
title: V1.1 分方向文献调研
created: 2026-12-06
updated: 2026-12-06
type: summary
tags: [phd, dissertation, motion-planning]
sources: ["../../01-thesis/论文思路/博士论文思路.md"]
---

# V1.1 分方向文献调研

**所有条目待核验，交接中的检索状态不等于本地全文审读。**

# 博士论文专题文献调研与阅读路线 V1.1

更新日期：2026-12-06。对应《协作机器人多物理约束时间最优运动规划方法研究》。

本轮范围为公开检索记录及已查阅的综述/论文参考文献表。共整理 **176 条记录（175 条非专利文献候选，另1条专利线索）**。这不是已逐篇精读、著录完毕的正式参考文献表；引用链条目须打开原文核对。部分近期记录的题名、卷期及发表状态仍待复核。未访问收费全文的记录不作具体性能或定理结论。非专利候选包含综述、会议论文、预印本及少量其他类型文献，不能一律视为已发表期刊论文。原稿172篇目标用于建设文献库，不代表北航强制篇数。

## 检索策略及证据分级

- D：time-optimal path parameterization、third-order constraints、jerk、trajectory scaling、reachability analysis。
- V：input shaping、path parameterization、path-accurate、configuration-dependent vibration、flexible joint、settling time。
- E：regenerative drives、robot power constraints、DC-bus voltage、constant power load、source dynamics、hybrid system。
- L：robot model identification、residual learning、GP-MPC、robust adaptive MPC、LMPC、conformal prediction、safety filter。

直接记录指本轮检索到题名/摘要或出版入口，并不等于全文审阅；引用链候选的链接指向其来源论文的参考文献表；检索线索必须校对题名；专利线索须核对官方著录和权利要求。正式引用建议用 DOI/Crossref、出版社、机构库核对后导入Zotero；未获全文者暂不据此断言方法细节。

| 核验状态 | 条数 |
|---|---:|
| 直接检索记录（待全文） | 84 |
| 引用链/回溯候选 | 5 |
| 检索线索（题名需核） | 8 |
| 引用链候选（未逐篇核验） | 78 |
| 专利线索（不计论文） | 1 |

## 推荐阅读顺序与产出

| 阶段 | 文献 | 阅读后必须形成的成果 |
|---|---|---|
| 1 机械基线 | D01–D07、D10、D14 | 约束映射、可控域、三阶奇异点及固定路径方法比较 |
| 2 保路径振动 | V01–V09、V10–V14，D10 | 统一对照：保路径、模态时变、过程/终端约束、时间目标、实机证据；V12仅查新 |
| 3 电气耦合 | E01–E04、E10–E13 | 机器人侧净功率、源-负载模型、母线动态约束、稳定性与能量约束区别 |
| 4 学习鲁棒 | L01–L05、L07–L17、L19–L21 | 参数与残差辨识、联合预测界、递归可行性条件、LMPC和RL定位 |
| 5 扩展引用链 | 各类P2 | 完整绪论专题综述、逐条回溯并记录适用边界 |

## D 动力学与路径参数化

| 索引 | 文献题名或候选检索记录 | 证据状态 | 阅读作用 |
|---|---|---|---|
| D01 | [Time-Optimal Control of Robotic Manipulators Along Specified Paths](https://doi.org/10.1177/027836498500400301) | 直接检索记录（待全文） | Bobrow et al., 1985；经典力矩约束TOPP |
| D02 | [Minimum-time control of robotic manipulators with geometric path constraints](https://rtcl.eecs.umich.edu/rtclweb/assets/publications/1985/shin1985minimumtimecontrol.pdf) | 直接检索记录（待全文） | Shin, McKay, 1985；独立经典路线 |
| D03 | [Time-optimal path tracking for robots: a convex optimization approach](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链/回溯候选 | Verscheure et al., 2009；平方速度凸化；引文链待回溯原文 |
| D04 | [Minimum-time speed optimisation over a fixed path](https://stanford.edu/~boyd/papers/speed_opt.html) | 直接检索记录（待全文） | Lipp, Boyd, 2014；固定路径凸优化 |
| D05 | [A New Approach to Time-Optimal Path Parameterization Based on Reachability Analysis](https://arxiv.org/abs/1707.07239) | 直接检索记录（待全文） | Pham, Pham；TOPP-RA |
| D06 | [Time-Optimal Path Following for Robots with Convex-Concave Constraints using Sequential Convex Programming](https://scholar.google.com/scholar?q=Time-Optimal+Path+Following+for+Robots+with+Convex-Concave+Constraints+using+Sequential+Convex+Programming) | 引用链/回溯候选 | Debrouwere et al., 2013；SCP，待回溯出版页 |
| D07 | [On the Structure of the Time-Optimal Path Parameterization Problem with Third-Order Constraints](https://arxiv.org/abs/1609.05307) | 直接检索记录（待全文） | Pham, Pham；三阶TOPP结构、奇异点和连接问题 |
| D08 | [Online trajectory scaling for manipulators subject to high-order kinematic and dynamic constraints](https://air.unipr.it/handle/11381/2361901) | 直接检索记录（待全文） | 高阶在线重定时 |
| D09 | [A Predictive Technique for the Real-Time Trajectory Scaling under High-Order Constraints](https://iris.unibs.it/handle/11379/553855) | 直接检索记录（待全文） | 高阶预测时间缩放 |
| D10 | [Path-Accurate Online Trajectory Generation for Jerk-Limited Industrial Robots](https://elib.dlr.de/101288/) | 直接检索记录（待全文） | Lange, Albu-Schäffer, 2016；保路径插补 |
| D11 | [Predictive joint trajectory scaling for manipulators with kinodynamic constraints](https://re.public.polimi.it/handle/11311/1255956) | 直接检索记录（待全文） | 预测式动力学约束缩放 |
| D12 | [Sampling-based time-optimal path parameterization with jerk constraints](https://doi.org/10.1016/j.robot.2023.104530) | 直接检索记录（待全文） | 三阶采样搜索 |
| D13 | [On the performance of jerk-constrained time-optimal trajectory planning for industrial manipulators](https://arxiv.org/abs/2404.07889) | 直接检索记录（待全文） | 2024预印本；对比基准 |
| D14 | [Time-Optimal Path Tracking via Reachability Analysis](https://arxiv.org/abs/1709.05101) | 直接检索记录（待全文） | 跟踪控制与可达性 |
| D15 | [A real-time trajectory planning method for enhanced path-tracking performance of serial manipulators](https://www.sciencedirect.com/science/article/pii/S0094114X20303694) | 直接检索记录（待全文） | 在线规划 |
| D16 | [Cooperative multi-arm time-optimal path parameterization with third-order constraints（题名待核）](https://doi.org/10.1109/IROS58592.2024.10802342) | 检索线索（题名需核） | Dio, Graichen, Völz, 2024；多臂高阶约束 |
| D17 | [Optimal time trajectories for industrial robots with torque, power, jerk and energy consumed constraints](https://www.emerald.com/ir/article-abstract/39/1/92/181401/Optimal-time-trajectories-for-industrial-robots) | 直接检索记录（待全文） | 力矩、功率、Jerk与能耗，直接查新对象 |
| D18 | [A Cartesian-Based Trajectory Optimization with Jerk Constraints for a Robot](https://pmc.ncbi.nlm.nih.gov/articles/PMC10138148/) | 直接检索记录（待全文） | 笛卡尔Jerk |
| D19 | [Time-Jerk Optimal Robotic Trajectory Planning Under Jerk and Continuity Constraints via Convex Optimization](https://doi.org/10.3390/act14060272) | 直接检索记录（待全文） | 时间-Jerk折中，不等价于纯时间最优 |
| D20 | [Jerk-limited Real-time Trajectory Generation with Arbitrary Target States](https://arxiv.org/abs/2105.04830) | 直接检索记录（待全文） | Ruckig；点到点而非一般固定路径 |
| D21 | [A General, Fast, and Robust Implementation of the Time-Optimal Path Parameterization Algorithm](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链/回溯候选 | Pham, 2014；引文链待回溯原文 |
| D22 | [Complete and time-optimal path-constrained trajectory planning with torque and velocity constraints: theory and applications](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链/回溯候选 | Shen et al., 2018；引文链待回溯原文 |
| D23 | [Inertial Parameter Identification in Robotics: A Survey](https://doi.org/10.3390/app11094303) | 直接检索记录（待全文） | 动力学模型辨识 |
| D24 | [A Receding Horizon Online Trajectory Generation Method for Time-Efficient Path Tracking with Dynamic Factors](https://ieeexplore.ieee.org/document/10733982) | 直接检索记录（待全文） | 在线预测规划 |
| D25 | [Design of jerk model and optimal time trajectory planning method based on smooth continuous oscillatory type curves](https://doi.org/10.1016/j.mechmachtheory.2025.106342) | 直接检索记录（待全文） | 高阶平滑 |
| D26 | [A geometric characterization of observability in inertial parameter identification（题名待核）](https://doi.org/10.1177/02783649241258215) | 检索线索（题名需核） | 参数可观测性 |
| D27 | [Sequential semidefinite optimization for physically and statistically consistent robot identification](https://www.sciencedirect.com/science/article/pii/S0967066120302690) | 直接检索记录（待全文） | 物理一致辨识 |
| D28 | [Kunz, Stilman (2012) — Time-optimal trajectory generation for path following with bounded acceleration and velocity](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| D29 | [Verschueren et al. (2016) — Time-optimal motion planning for n-DOF robot manipulators using a path-parametric system reformulation](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| D30 | [Constantinescu, Croft (2000) — Smooth and time-optimal trajectory planning for industrial manipulators along specified paths](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| D31 | [Gasparetto et al. (2012) — Experimental validation and comparative analysis of optimal time-jerk algorithms for trajectory planning](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| D32 | [Liu, Lai, Wu (2013) — Time-optimal and jerk-continuous trajectory planning for robot manipulators with kinematic constraints](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| D33 | [Liu et al. (2016) — Smooth trajectory planning for a parallel manipulator with joint friction and jerk constraints](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| D34 | [Lu, Lin (2018) — Smooth motion control of rigid robotic manipulators with constraints on high-order kinematic variables](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |

## V 振动与保路径整形

| 索引 | 文献题名或候选检索记录 | 证据状态 | 阅读作用 |
|---|---|---|---|
| V01 | [Preshaping Command Inputs to Reduce System Vibration](https://doi.org/10.1115/1.2894142) | 直接检索记录（待全文） | Singer, Seering, 1990；输入整形基础 |
| V02 | [Command shaping for flexible systems: A review of the first 50 years](https://academic.oup.com/ijpem/article-abstract/10/4/153/8777410) | 直接检索记录（待全文） | Singhose, 2009；整形综述 |
| V03 | [Modeling and control of elastic joint robots](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链/回溯候选 | Spong, 1987；引文链待回溯原文 |
| V04 | [Preshaping input trajectories of industrial robots for vibration suppression](https://www.sciencedirect.com/science/article/pii/S0736584518300693) | 直接检索记录（待全文） | Kim, Croft；工业机器人 |
| V05 | [Time-Optimal and Smooth Trajectory Planning for Robot Manipulators](https://doi.org/10.1007/s12555-019-0703-3) | 直接检索记录（待全文） | Zhang et al.；时间律后处理整形，查新重点 |
| V06 | [Vibration control of industrial robot arms by multi-mode time-varying input shaping](https://www.sciencedirect.com/science/article/pii/S0094114X20302925) | 直接检索记录（待全文） | 多模态时变整形 |
| V07 | [On time-optimal trajectory planning for a flexible link robot](https://doi.org/10.1177/0959651813500486) | 直接检索记录（待全文） | 柔性时间最优 |
| V08 | [Time-Optimal Trajectory Planning for Flexible Joint Robots](https://research.uniroma1.it/en/pubblicazioni/47935) | 直接检索记录（待全文） | 柔性关节 |
| V09 | [Time-varying input shaping technique applied to vibration reduction of an industrial robot](https://www.sciencedirect.com/science/article/pii/S0967066104000450) | 直接检索记录（待全文） | 时变整形 |
| V10 | [Improved S-curve trajectory and local input shaping for vibration suppression（题名待核）](https://doi.org/10.1177/17298806261431130) | 检索线索（题名需核） | Liu et al., 2026；局部整形 |
| V11 | [Trajectory generation for NURBS toolpath via reparameterization function with low residual vibration](https://www.sciencedirect.com/science/article/pii/S0888327026008277) | 直接检索记录（待全文） | 2026；重参数化，关键对比 |
| V12 | [Method and apparatus for shaping robot trajectories（专利候选 CN122683703A）](https://eureka.patsnap.com/patent/CN122683703A) | 专利线索（不计论文） | 非论文；第三方专利页面，待CNIPA核验 |
| V13 | [An adaptive trajectory vibration suppression method for robots considering pose-dependent dynamics](https://www.sciencedirect.com/science/article/pii/S0736584526002772) | 直接检索记录（待全文） | 2026；构型相关 |
| V14 | [Near Time-Optimal Trajectory Generation for Flexible Systems Utilizing Time-Optimal Motion Primitives](https://doi.org/10.1049/cth2.70141) | 直接检索记录（待全文） | 柔性系统近时间最优 |
| V15 | [Flexible robot manipulator path design to reduce the endpoint residual vibration under torque constraints](https://www.sciencedirect.com/science/article/pii/S0022460X03008253) | 直接检索记录（待全文） | 力矩限制与终端振动 |
| V16 | [Analysis and Control of a Flexible Robot Arm by Using Experimental Modal Analysis](https://doi.org/10.1299/jsmec1988.33.634) | 直接检索记录（待全文） | 模态实验 |
| V17 | [Modeling of Configuration-Dependent Flexible Joints for a Parallel Robot](https://doi.org/10.1155/2010/143961) | 直接检索记录（待全文） | 构型相关柔性 |
| V18 | [Design of an adaptive multi-frequency input shaping controller with a wide band for industrial robotic arms](https://doi.org/10.1007/s12206-026-0251-8) | 直接检索记录（待全文） | 宽带多频整形 |
| V19 | [Feliu, Rattan, Brown (1990) — Adaptive control of a single-link flexible manipulator](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V20 | [Ma, Cao, Qiao (2013) — Polynomial-method-based design of low-order controllers for two-mass systems](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V21 | [Dubay, Hassan, Li (2014) — Finite element based model predictive control for active vibration suppression of a one-link flexible manipulator](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V22 | [Shan et al. (2022) — Residual vibration reduction of high-speed pick-and-place parallel robot using input shaping](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V23 | [Dumanli, Sencer (2020) — Robust trajectory generation for multi-axis vibration avoidance](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V24 | [Khoshdarregi, Tappe, Altintas (2014) — Integrated five-axis trajectory shaping and contour error compensation for high-speed CNC machine tools](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V25 | [Singhose, Porter, Tuttle (1997) — Vibration reduction using multi-hump input shapers](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V26 | [Shao, Zhang, Liu (2012) — Trajectory optimization method of special operation redundant robot for vibration suppression](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V27 | [Aspinwall (1980) — Acceleration profiles for minimizing residual response](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V28 | [Biagiotti, Melchiorri (2021) — Optimization of generalized S-curve trajectories for residual vibration suppression and compliance with kinematic bounds](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V29 | [Lee, Ha (2020) — Optimization process for polynomial motion profiles to achieve fast movement with low vibration](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V30 | [Li, Le, Gong (2009) — Motion profile design to reduce residual vibration of high-speed positioning stages](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V31 | [Nguyen, Chen, Ng (2007) — Planning algorithms for s-curve trajectories](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V32 | [Liu, Cui, Li (2023) — Time-optimal asymmetric S-curve trajectory planning of redundant manipulators under kinematic constraints](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V33 | [Hassan, Gouttefarde, Chemori (2022) — Time-optimal pick-and-throw S-curve trajectories for fast parallel robots](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V34 | [Bai, Chen, Sun (2018) — Time-optimal freeform S-curve profile under positioning error and robustness constraints](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V35 | [Ha, Rew, Kim (2013) — Robust zero placement for motion control of lightly damped systems](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V36 | [Lou et al. (2015) — Optimal trajectory planning and linear velocity feedback control of a flexible piezoelectric manipulator for vibration suppression](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V37 | [Xie, Huang, Liang (2013) — Vibration reduction for flexible systems by command smoothing](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V38 | [Thomsen et al. (2019) — Smooth online time-varying input shaping with fractional delay FIR filtering](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V39 | [Liu, Chen (2018) — Combined S-curve feedrate profiling and input shaping for glass substrate transfer robot vibration suppression](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V40 | [Tho, Kaneshige, Terashima (2020) — Minimum-time S-curve commands for vibration-free transportation of an overhead crane with actuator limits](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V41 | [Readman, Belanger — Analysis and control of a flexible joint robot](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V42 | [Yoshikawa, Murakami, Hosoda — Modelling and control of a three degree of freedom manipulator with two flexible links](https://journals.sagepub.com/doi/full/10.1177/17298806261431130) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V43 | [Smith (1957) — Posicast control of damped oscillatory systems](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V44 | [Singhose, Seering, Singer (1994) — Residual vibration reduction using vector diagrams to generate shaped inputs](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V45 | [Li, Luo, Huang — Active vibration control of flexible joint manipulator using input shaping and adaptive parameter auto disturbance rejection controller](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V46 | [Solatges et al. (2017) — Adaptive input shaper design for flexible robot manipulators](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| V47 | [Subudhi, Morris (2002) — Dynamic modeling, simulation and control of a manipulator with flexible links and joints](https://link.springer.com/article/10.1007/s12555-019-0703-3) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |

## E 机电耦合与电气系统

| 索引 | 文献题名或候选检索记录 | 证据状态 | 阅读作用 |
|---|---|---|---|
| E01 | [Trajectory Optimization of Robots With Regenerative Drive Systems: Numerical and Experimental Results](https://arxiv.org/abs/1804.00311) | 直接检索记录（待全文） | 再生驱动与能耗优化、实机；查新重点 |
| E02 | [Time-optimal robot path tracking with power and friction constraints（题名待核）](https://doi.org/10.1002/pamm.201110013) | 检索线索（题名需核） | 功率约束，待核全文 |
| E03 | [Time-optimal path tracking for robots under dynamics constraints based on convex optimization](https://www.cambridge.org/core/journals/robotica/article/abs/timeoptimal-path-tracking-for-robots-under-dynamics-constraints-based-on-convex-optimization/AC2CEFF7B754F846499CE072D2DB2CDE) | 直接检索记录（待全文） | 动力学凸优化 |
| E04 | [Convex Optimization approach for Time-Optimal Path Tracking of Robots with Speed Dependent Constraints](https://www.sciencedirect.com/science/article/pii/S1474667016459823) | 直接检索记录（待全文） | 速度相关限制 |
| E05 | [Minimization of the Energy Consumption in Industrial Robots through Regenerative Drives and Optimally Designed Compliant Elements](https://doi.org/10.3390/app10217475) | 直接检索记录（待全文） | 再生与柔性 |
| E06 | [A Review on Energy-Saving Optimization Methods for Robotic and Automatic Systems](https://doi.org/10.3390/robotics6040039) | 直接检索记录（待全文） | 节能综述 |
| E07 | [A Scoping Review of Energy Consumption in Industrial Robotics](https://www.mdpi.com/2075-1702/13/7/542) | 直接检索记录（待全文） | 节能综述 |
| E08 | [Optimization of energy consumption in industrial robots, a review](https://doi.org/10.1016/j.cogr.2023.05.003) | 直接检索记录（待全文） | 能耗综述 |
| E09 | [On the Trajectory Planning for Energy Efficiency in Industrial Robotic Systems](https://doi.org/10.3390/robotics9040089) | 直接检索记录（待全文） | 轨迹节能 |
| E10 | [Constant power loads and their effects in DC distributed power systems: A review](https://www.sciencedirect.com/science/article/pii/S1364032117300412) | 直接检索记录（待全文） | 恒功率负载与动态稳定性 |
| E11 | [Constant Power Loads (CPL) with Microgrids: Problem Definition, Stability Analysis and Compensation Techniques](https://doi.org/10.3390/en10101656) | 直接检索记录（待全文） | 负阻抗机理 |
| E12 | [Comparative Study of Control Strategies for Stabilization and Performance Improvement of DC Microgrids with a CPL Connected](https://doi.org/10.3390/en13102663) | 直接检索记录（待全文） | 稳定化 |
| E13 | [Active stabilization methods of electric power systems with constant power loads: a review](https://doi.org/10.1007/s40565-014-0066-y) | 直接检索记录（待全文） | 稳定化综述 |
| E14 | [DC microgrid stability control with constant power load: a review](https://www.sciopen.com/article/10.62756/jmsi.1674-8042.2024053) | 直接检索记录（待全文） | 电气邻域理论 |
| E15 | [Constant power load issue in DC/DC multi-converter systems: past studies and recent trends](https://www.sciencedirect.com/science/article/abs/pii/S0378779624007375) | 直接检索记录（待全文） | 多转换器稳定性 |
| E16 | [Stability analysis of DC microgrids with constant power load under distributed control methods](https://www.sciencedirect.com/science/article/pii/S0005109817306386) | 直接检索记录（待全文） | 稳定性 |
| E17 | [Adaptive negative impedance strategy for stability improvement in DC microgrid with constant power loads](https://www.sciencedirect.com/science/article/pii/S0045790621002767) | 直接检索记录（待全文） | 负阻抗 |
| E18 | [Energy Saving Trajectory Planning for Industrial Robot in Manufacturing Environment](https://robot.sia.cn/en/article/doi/10.13973/j.cnki.robot.200489) | 直接检索记录（待全文） | 工业机器人节能 |
| E19 | [Energy-efficient trajectory planning for an industrial robot using a multi-objective optimisation approach](https://www.sciencedirect.com/science/article/pii/S2351978918306516) | 直接检索记录（待全文） | 时间与能耗 |
| E20 | [Trajectory Planning for Robotic Manipulators in Automated Palletizing: A Comprehensive Review](https://doi.org/10.3390/robotics14050055) | 直接检索记录（待全文） | 工程场景 |
| E21 | [Energy-Conscious Trajectory Methods for Robotic Manipulators: A Systematic Review](https://pubs2.ascee.org/index.php/IJRCS/article/view/2304/0) | 直接检索记录（待全文） | 文献拓展 |
| E22 | [Automatic Optimization of Industrial Robotic Workstations for Sustainable Energy Consumption](https://doi.org/10.3390/ai7010017) | 直接检索记录（待全文） | 工程节能 |

## L 机理数据融合与鲁棒学习

| 索引 | 文献题名或候选检索记录 | 证据状态 | 阅读作用 |
|---|---|---|---|
| L01 | [Robot Model Identification and Learning: A Modern Perspective](https://doi.org/10.1146/annurev-control-061523-102310) | 直接检索记录（待全文） | 辨识与学习综述 |
| L02 | [Safe Learning in Robotics: From Learning-Based Control to Safe Reinforcement Learning](https://arxiv.org/abs/2108.06266) | 直接检索记录（待全文） | 安全学习综述 |
| L03 | [Learning-Based Model Predictive Control: Toward Safe Learning in Control](https://doi.org/10.1146/annurev-control-090419-075625) | 直接检索记录（待全文） | 学习型MPC综述 |
| L04 | [Linear Matrix Inequalities for Physically Consistent Inertial Parameter Identification: A Statistical Perspective on the Mass Distribution](https://arxiv.org/abs/1701.04395) | 直接检索记录（待全文） | Wensing et al.；物理一致性 |
| L05 | [Self-Correcting Quadratic Programming-Based Robot Control](https://infoscience.epfl.ch/entities/publication/3b7cdb84-cd8f-4767-a226-bef4c275fa22) | 直接检索记录（待全文） | GP残差与QP |
| L06 | [Deep Lagrangian Networks: Using Physics as Model Prior for Deep Learning](https://arxiv.org/abs/1907.04490) | 直接检索记录（待全文） | DeLaN；原稿链接 |
| L07 | [Cautious Model Predictive Control Using Gaussian Process Regression](https://arxiv.org/abs/1705.10702) | 直接检索记录（待全文） | GP不确定性传播 |
| L08 | [Adaptive Model Predictive Control with Robust Constraint Satisfaction](https://www.sciencedirect.com/science/article/pii/S2405896317308807) | 直接检索记录（待全文） | 集合自适应 |
| L09 | [Robust MPC with recursive model update](https://www.sciencedirect.com/science/article/pii/S0005109819300731) | 直接检索记录（待全文） | 模型更新与约束 |
| L10 | [A robust adaptive model predictive control framework for nonlinear uncertain systems](https://doi.org/10.1002/rnc.5147) | 直接检索记录（待全文） | 非线性鲁棒自适应 |
| L11 | [Online learning-based model predictive control with Gaussian process models and stability guarantees](https://doi.org/10.1002/rnc.5361) | 直接检索记录（待全文） | 在线GP-MPC |
| L12 | [A robust and adaptive MPC formulation for Gaussian process models](https://spiral.imperial.ac.uk/entities/publication/dcab53a9-a1a1-46e2-9fc1-5e63d6516499) | 直接检索记录（待全文） | GP鲁棒自适应；核实适用假设 |
| L13 | [Learning Model Predictive Control for Iterative Tasks: A Data-Driven Control Framework](https://arxiv.org/abs/1609.01387) | 直接检索记录（待全文） | Rosolia, Borrelli；LMPC |
| L14 | [Minimum Time Learning Model Predictive Control](https://doi.org/10.1002/rnc.5284) | 直接检索记录（待全文） | 最短时间LMPC |
| L15 | [A predictive safety filter for learning-based control of constrained nonlinear dynamical systems](https://www.sciencedirect.com/science/article/pii/S0005109821001175) | 直接检索记录（待全文） | 安全过滤 |
| L16 | [Learning Time-optimized Path Tracking with or without Sensory Feedback](https://ieeexplore.ieee.org/document/9982053) | 直接检索记录（待全文） | RL路径跟踪 |
| L17 | [Robust Learning Model Predictive Control for Linear Systems Performing Iterative Tasks](https://arxiv.org/abs/1911.09234) | 直接检索记录（待全文） | 鲁棒LMPC |
| L18 | [Learning safety in model-based reinforcement learning using model predictive control and Gaussian processes](https://www.sciencedirect.com/science/article/pii/S2405896323009308) | 直接检索记录（待全文） | 模型强化学习 |
| L19 | [Adaptive Conformal Inference Under Distribution Shift](https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html) | 直接检索记录（待全文） | 漂移与校准 |
| L20 | [Conformal Inference for Online Prediction with Arbitrary Distribution Shifts](https://www.jmlr.org/beta/papers/v25/22-1218.html) | 直接检索记录（待全文） | 在线校准 |
| L21 | [Safety-Critical Control with Uncertainty Quantification using Adaptive Conformal Prediction](https://arxiv.org/abs/2407.03569) | 直接检索记录（待全文） | 安全控制与校准 |
| L22 | [Conformal Prediction: A Data Perspective](https://doi.org/10.1145/3736575) | 直接检索记录（待全文） | 综述 |
| L23 | [Safety Filters for Learning-Based Control: A Unified View](https://doi.org/10.1146/annurev-control-071723-102940) | 直接检索记录（待全文） | 安全过滤综述；题名细节待核 |
| L24 | [Robust learning-based iterative model predictive control for unknown nonlinear systems](https://doi.org/10.1049/cth2.12764) | 直接检索记录（待全文） | 未知系统迭代MPC |
| L25 | [Robust adaptive MPC with persistent excitation（题名待核）](https://www.sciencedirect.com/science/article/pii/S0005109823001115) | 检索线索（题名需核） | 持续激励 |
| L26 | [Robust adaptive MPC with performance and parameter estimation（题名待核）](https://doi.org/10.1002/rnc.5175) | 检索线索（题名需核） | 参数估计 |
| L27 | [Adaptive Scenario-Based Predictive Control with Set Membership（题名待核）](https://www.sciencedirect.com/science/article/pii/S2405896325027314) | 检索线索（题名需核） | 集合辨识 |
| L28 | [Adaptive robust predictive control with sample-based persistent excitation](https://www.sciencedirect.com/science/article/abs/pii/S2405896323015343) | 直接检索记录（待全文） | 自适应控制 |
| L29 | [Dual adaptive MPC using exact set-membership reformulation](https://www.sciencedirect.com/science/article/pii/S2405896323015355) | 直接检索记录（待全文） | 双重控制 |
| L30 | [Time-aware Motion Planning in Dynamic Environments with Conformal Prediction](https://proceedings.mlr.press/v331/liang26a.html) | 直接检索记录（待全文） | 在线概率约束 |
| L31 | [Learning MPC for iterative tasks: computationally efficient linear-system formulation（题名待核）](https://www.sciencedirect.com/science/article/pii/S2405896317306523) | 检索线索（题名需核） | LMPC实时性 |
| L32 | [Kristensen, Madsen, Jørgensen (2004) — Parameter estimation in stochastic grey-box models](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L33 | [Schoukens, Ljung (2019) — Nonlinear system identification: a user-oriented road map](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L34 | [Brunot et al. (2020) — Output error methods for robot identification](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L35 | [Swevers et al. (1997) — Optimal robot excitation and identification](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L36 | [Gautier, Janot, Vandanjon (2012) — A new closed-loop output error method for parameter identification of robot dynamics](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L37 | [Atkeson, An, Hollerbach (1986) — Estimation of inertial parameters of manipulator loads and links](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L38 | [Mayeda, Yoshida, Osuka (1988) — Base parameters of manipulator dynamic models](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L39 | [Gautier, Khalil (1988) — A direct determination of minimum inertial parameters of robots](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L40 | [Khalil, Kleinfinger (1987) — Minimum operations and minimum parameters of the dynamic models of tree structure robots](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L41 | [Ros, Iriarte, Mata (2012) — 3D inertia transfer concept and symbolic determination of the base inertial parameters](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L42 | [Gautier (1991) — Numerical calculation of the base inertial parameters of robots](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L43 | [Janot, Vandanjon, Gautier (2013) — A generic instrumental variable approach for industrial robot identification](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L44 | [Janot, Vandanjon, Gautier (2009) — Using robust regressions and residual analysis to verify the reliability of LS estimation: application in robotics](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L45 | [Ramdani, Poignet (2005) — Robust dynamic experimental identification of robots with set membership uncertainty](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L46 | [Jovic et al. (2016) — Humanoid and human inertia parameter identification using hierarchical optimization](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L47 | [Hahn et al. (2019) — Real2Sim: visco-elastic parameter estimation from dynamic motion](https://doi.org/10.1146/annurev-control-061523-102310) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L48 | [Morari, Lee (1999) — Model predictive control: past, present and future](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L49 | [Darby, Nikolaou (2012) — MPC: current practice and challenges](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L50 | [Bemporad, Morari (1999) — Robust model predictive control: a survey](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L51 | [Mesbah (2016) — Stochastic model predictive control: an overview and perspectives for future research](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L52 | [Lee, Lee (2007) — Iterative learning control applied to batch processes: an overview](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L53 | [Cueli, Bordons (2008) — Iterative nonlinear model predictive control. Stability, robustness and applications](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L54 | [Domahidi et al. (2011) — Learning a feasible and stabilizing explicit model predictive control law by robust optimization](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L55 | [Mayne et al. (2000) — Constrained model predictive control: stability and optimality](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L56 | [Piché et al. (2000) — Nonlinear model predictive control using neural networks](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L57 | [Nagabandi et al. (2019) — Learning to adapt in dynamic, real-world environments through meta-reinforcement learning](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L58 | [Coulson, Lygeros, Dörfler (2019) — Data-enabled predictive control: in the shallows of the DeePC](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L59 | [Heirung, Foss, Ydstie (2015) — MPC-based dual control with online experiment design](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L60 | [Genceli, Nikolaou (1996) — New approach to constrained predictive control with simultaneous model identification](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L61 | [Marafioti, Bitmead, Hovd (2014) — Persistently exciting model predictive control](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L62 | [Thangavel et al. (2018) — Dual robust nonlinear model predictive control: a multi-stage approach](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L63 | [Terzi et al. (2018) — Learning multi-step prediction models for receding horizon control](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L64 | [Terzi et al. (2018) — Robust predictive control with data-based multi-step prediction models](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L65 | [Terzi et al. (2019) — Learning-based predictive control for linear systems: a unitary approach](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L66 | [Di Cairano (2016) — Indirect adaptive model predictive control for linear systems with polytopic uncertainty](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L67 | [Zhou et al. (2017) — Indirect adaptive model predictive control for output tracking of uncertain linear polytopic systems](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L68 | [Fukushima, Kim, Sugie (2007) — Adaptive model predictive control for a class of constrained linear systems based on the comparison model](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L69 | [Kim, Sugie (2008) — Adaptive receding horizon predictive control for constrained discrete-time linear systems with parameter uncertainties](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L70 | [Adetola, DeHaan, Guay (2009) — Adaptive model predictive control for constrained nonlinear systems](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L71 | [Adetola, Guay (2011) — Robust adaptive MPC for constrained uncertain nonlinear systems](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L72 | [Gonçalves, Guay (2016) — Robust discrete-time set-based adaptive predictive control for nonlinear systems](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |
| L73 | [Canale, Fagiano, Signorile (2011) — Robust design of predictive controllers using set membership identified models](https://doi.org/10.1146/annurev-control-090419-075625) | 引用链候选（未逐篇核验） | 从所列综述/相关论文参考文献回溯，题名、作者、年份及DOI待原文核定 |

## 查新矩阵与172篇目标管理

建议进一步按机械路径规划、结构振动、电源/驱动动态、系统辨识、鲁棒/学习控制、综合工程及标准分配。当前电气文献相对不足，尤其公共母线与机器人任务约束的交叉文献、厂家技术资料、混杂系统及可达性理论需专门补齐。对172篇候选去重后，继续补充至172篇**逐条核验、有正式著录且与正文相关**的文献，而不是为了篇数引入边缘主题。推荐对核心论文填写：固定路径/可变路径、时间目标、约束阶次、振动过程/终端、母线模型与能量方向、参数不确定性、可行性/最优性证明、真实实验平台、代码可复现性、尚未覆盖问题。精读V05/V11、D07/D10、E01/E10、L13/L14/L15后再收敛创新点。

正式参考文献按北航适用撰写规范和正文实际引用顺序生成，本索引稳定ID不作为最终参考文献序号。建议将每篇原文、BibTeX、阅读笔记和对照矩阵放入本地论文工程，不在未核验前直接引用本表中的二手记录。
