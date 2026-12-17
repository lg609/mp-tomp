# 三阶 TOPP-RA / IRC 公开证据与独立实现方案

版本 V0.1 | 2026-12-10 | 研究笔记（非商业源码复现、非实验报告）

归属：第三章 3.3.2、3.3.4、3.4.2、3.4.5；建议归档 `04-methods/topp3/`。遵循 phd-thesis-workflow 1.1.0。

## 1. 证据及界限

- Wang, Yan, Hu, Li, *Reachability-Augmented Dual Dynamic Programming for Optimal Path Parameterization*, arXiv:2605.19089, 首发 2026-05-18。https://arxiv.org/abs/2605.19089 。本次能读取的全文快照包含 V-B 和 VI 节、表 II；未能单独核验 v2 全文。V-B 给出方向投影和沿边/面搜索两种可控集计算；VI-A 给出二阶初始化，常规 RA 顶点上限 16，并定义 RA-IRC 为改进可达集的 RA 对照。
- IROS 2025, *Time-Optimal Path Parameterization with Viscous Friction and Jerk Constraints based on Reachability Analysis*, DOI https://doi.org/10.1109/IROS60139.2025.11247321 。本次核查公开摘要及会议介绍 https://rasevents.org/presentation?id=163970 ，未获得全文；其射线搜索可控集近似由摘要支持。
- COPP 开源仓库 https://github.com/TOPP-THU/copp ；公开 Rust API https://docs.rs/copp/latest/copp/solver/topp3_socp/struct.Topp3Problem.html （搜索索引可见线性化公式，直接打开失败）；PRO https://copp.pro/ 。PRO 的 TOPP3-RA 完整实现未获得。不能确认商业版与论文 IRC 相同、采用何种 LP 内核、具体容差或迭代规则。
- 相关边界处理论文 Wang et al., IJMTM 215 (2026), 104355, https://doi.org/10.1016/j.ijmachtools.2025.104355 。本次只核对摘要及 RDDP 文中引用的边界处理。

作者表 II：随机 100 条七轴五次样条、1000 段、纯运动学约束，Intel Core Ultra 9 275HX，Rust。TOPP2-RA 0.433 ms / 30.399 s；TOPP3-RA 24.299 ms / 30.768 s；TOPP3-RA-IRC 9.742 ms / 30.768 s；GOPP3-RDDP 64.503 ms / 30.761 s；GOPP3-SOCP 345.298 ms / 30.760 s。作者报告，未独立复现。官网 10.6 ms 属另一公开报告，不视为同组数据。

## 2. 独立推导（沿用 ARAL 符号）

x=sd², a=sdd, w=sddd/sd；仅在 sd>0 的内部使用。RDDP 论文第一状态为 x/2，第二状态为 a。区间 h 内恒 w：

    x+ = x + 2h a + h² w
    a+ = a + h w

关节 jerk = sqrt(x)*(qs*w + 3*qss*a + qsss*x)。对称正 jerk 上限 J，分别建立正负号行：

    ±(qs*w + 3*qss*a + qsss*x) <= J/sqrt(x)

在正参考 xbar 处取凸函数 x^(-1/2) 的切线下界，获得充分条件：

    (±qsss + J/(2*xbar^(3/2)))*x ± 3*qss*a ± qs*w <= 3*J/(2*sqrt(xbar))

切线内近似只在对应配点成立；不能自动保证区间连续可行。线性化点非三阶可行也可以构造充分条件，但可能无解。可用已验证慢速初始轨迹、保守全局速度上界、重新线性化和网格细化。不能静默放宽 jerk。速度、加速度及无摩擦刚体力矩行可直接写成仿射不等式。

## 3. 多边形可控集

K_N 为终端点/边界弧接续集合；每个阶段组装 Hx*x+Ha*a+Hw*w<=d，含当前阶段约束和下一集合 Hnext*(Fz+Gw)<=dnext，F=[[1,2h],[0,1]], G=[h²,h]^T。投影 P_i=proj_(x,a)(H_i)，保留内近似 K_i⊆P_i。因为凸，已验证投影顶点的凸包仍在 P_i；反向归纳得到离散可行性。单点、线段、空集分别处理，不强行构造有面积的多边形。

公开路线 A：不同方向最大化 n^T z 的三维 LP，取投影点凸包。自适应方向可优先细化面积残差较大的边。支持半平面构成外近似，不能直接当可控集。

公开路线 B：先求一个三维 LP 支撑点，再跟踪投影轮廓所对应的三维多面体边或面；边上一维 LP，面上二维 LP。求出轮廓后删除最小局部三角形面积的非关键顶点，以限制规模。保留参考可行轨迹的节点和起止接续点。数值退化时回到三维 LP。此处是论文 V-B 思路，不是 PRO 源码。

独立工程备选 C（并非声称 COPP 使用）：Fourier–Motzkin 消元。对每行 p*x+q*a+r*w<=d，r>0 得上界 U=(d-p*x-q*a)/r，r<0 得下界 L=(d-p*x-q*a)/r，r=0 保留平面行。存在 w 当且仅当全部 L<=U 且零系数行成立（无某侧界时按无界处理；实际建议提供有限相位控制界或由物理约束获得界）。在二维状态有界盒中用半平面裁剪得到精确单步投影，再取保守内近似。行数约 m_lower*m_upper，先归一化、除冗余，警惕近零系数、薄域和误差。此方案适合验证 LP 投影结果，不一定比边界搜索快。

## 4. 前向求解和边界

给定 z_i，逐行更新 w 区间，选 w_max（h>0 时最大化 x_next）。检查后继在 K_next 且所有阶段行成立。该局部策略不保证连续/离散全局最优；若要提升最优性，使用独立 SOCP/SCP 或价值函数引导，并比较相同可行条件下的时间。RDDP 的 DDP 是 dual dynamic programming，而非 differential dynamic programming。

首端静止且 a=0，恒正物理 jerk 的首弧：x1=(v1)^2, a1=2*x1/(3h), j=2*x1^(3/2)/(9h²), T=3h/sqrt(x1)。尾端 a=-2*x/(3h)，正 jerk 恢复至零加速度。真实首尾弧约束需重新构造和验证，不能用普通恒 w 段从 (0,0) 出发，亦不能简单 epsilon 替代。可将接续线和边界弧的保守条件加入首尾可行域。一般非零边界、内部停车另处理。

## 5. ARAL 实施建议（尚未编码）

复用 `calStaticMVC`, `CapabilityProvider`, `Segment`, `pva`, `lookUpTable`，保留 GridDP 作为有限网格参考；新增 `LinearizedConstraintBuilder`, `ControllablePolygon`, `BackwardProjector3`, `ForwardGreedy3`, `ValidateTrajectory`。先以变量消元或固定方向三维 LP 实现正确性基线，再做顶点追踪。无须全局均匀路径网格，但所有 h_i 必须为正，且路径导数与坐标一致。现有二阶 TOPP 的经验 jerk 与实际分段恒加速度输出不直接用于三阶可行性证明。

TODO：本地实现与测试；三维 LP/消元相互交叉验证；对 N=100/500/1000、P=8/16/32、不同 jerk 强度比较成功率、P50/P95/P99 耗时、实际运动时间、段内最坏余量；覆盖零速、非零边界、退化系数、空域及薄域；验证固定路径、连续约束与回退；与 COPP 开源 LP/SOCP、GridDP 和解析算例比较。无连续域证书前仅称采样验证。不能宣称毫秒级性能或新颖性已经成立。
