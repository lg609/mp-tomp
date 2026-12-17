# 第四章与第六章：关节柔性主导的振动约束规划简化方案 V0.2

日期：2026-12-11；状态：研究建议，未进行实机辨识、数值求解或原创性查新。依据：phd-thesis-workflow V1.1.0。本文件是 ch04_vibration_topp_research_v0.1.md 的补充，不替换原文件或既定章标题。

## 1. 研究假设与边界
- 刚性固定底座、刚性负载、目标频段内关节柔性占主导；固定伺服参数，小幅扰动。轴承/连杆/安装结构模态若不可忽略，需要扩展模型。
- 不假定六轴各自对应一个独立模态。关节级辨识、整机级耦合模态计算、主导模态降阶规划。
- 构型与力矩不足以普遍决定模态：相同质量及质心而转动惯量不同的负载可具有完全相同的重力力矩向量；不同安装重力方向还改变重力切线刚度。推荐机理输入 q、M(q,p)、关节缓变弹性受载力矩 tau_bar、G_q(q,p,g_B)，其中 M 和 G_q 由已有动力学模型计算。安装姿态仅通过 g_B 进入的前提是底座刚性边界不变。
- 受载力矩用于关节切线刚度的工作点调度，区别于电机电流折算力矩以及动态激励力矩。迟滞、速度、温度及伺服参数影响是否需要纳入，由独立实验判断。

## 2. 第四章机理模型及规划
冻结构型、理想电机位置跟踪近似下，以关节弹性扰动 e（相对于局部平衡点）建立 M e_ddot + D e_dot + (K_j+G_q)e = f_exc。K_j=diag(k_i)，k_i 是弹性力矩对扭转角的局部导数。运动平衡点变化、实际伺服响应、速度相关项需建模或验证近似。若理想电机位置跟踪假设不成立，使用双惯量闭环状态空间模型。无阻尼近似求解 K_eff phi = omega^2 M phi；非比例阻尼或闭环情形用系统矩阵特征值计算。仅保留能解释目标输出响应的主导模态。

以现有 TOPP 变量 v=s_dot、a=s_ddot、u=s_dddot，固定路径 q(s)。关节加速度 q' a + q'' v^2；关节 jerk q' u+3q''va+q'''v^3。可将动态关节限值直接映射到 a,u 的区间交集；q'=0 时检查独立于控制量的约束。初期采用经校准的构型/惯量相关保守限幅，作为基线；核心采用模态状态预测约束。冻结模型及仿射离散传播条件下 z_next=z_free+G_u u，约束 z_next^T P z_next <= rho 构造一维二次不等式，可与机械 jerk 可行域求交。需验证区间内峰值、后续终端可控性；若预测模型依赖 u 则不能直接宣称二次凸性。频率低不等价于任意轨迹下应按固定比例降低 jerk；频率与阻尼本身也不能确定绝对振动幅值。终端保持残振及实际TCP误差阈值，并比较运动时间与稳定时间。局部可行不代表全局最优或递归可行。

## 3. 第六章机理与数据融合
优先辨识 K_j(tau_bar), D_j(tau_bar) 的低维残差，而非完全黑箱地拟合 q,tau 到频率。采用正值参数化（如 log k 的残差）并验证闭环稳定性及响应。对照 F0: q；F1: q,tau_bar；F2: q,M,tau_bar；F3: q,M,tau_bar,G_q（或物理模型+学习残差）；按未见负载/安装姿态/构型分组测试频率、阻尼、FRF及动态振动预测误差。若 F1 在限定域内达到预先设定的误差与约束要求，可部署为轻量代理模型；不能外推宣称等价。估计预测误差界并鲁棒化约束；数据不足或分布外则回退至已验证轨迹。GP/小网络只作候选，不预设必要性。

## 4. 最小可证伪实验
1. 关节台架：分级正负弹性力矩、不同负载惯量、小幅激励、重复加载与卸载；识别切线刚度、阻尼、迟滞。双编码器若可用则估计扭转角，校准齿轮比与零位。锁定或伺服保持的边界必须记录。
2. 整机：固定构型/负载下进行关节指令小幅扫频或多正弦、末端三轴加速度；增加上臂/前臂或底座测点区分遗漏模态，记录伺服、实际采样带宽及时间同步。选择性模态辨识用于初始化关节参数，独立轨迹验证多轴耦合模型。
3. 反例：相同质量与质心、不同转动惯量的负载；同一构型地装/壁装/倒装（在厂家允许的安全条件及刚性夹具下）；同静态力矩而不同惯量或重力切线刚度；相同运动状态不同振动历史。若平台不支持改变安装姿态，报告未验证，不声称跨安装泛化。
4. 规划：固定原始路径、统一机械限制及起始条件，比较第三章 TOPP、TOPP+ZVD/时变整形、模态调度限幅、模态状态预测约束。报告过程振动、残振、TCP误差、运动/等待/任务时间、计算开销、违反及失败率；阈值在实验前定义。正式编号由本地 experiment_index.csv 分配，原始数据只读。

## 5. 关键公开文献（出版社摘要/检索信息，全文待本地复核）
- Modeling and Identification of an Industrial Robot with a Selective Modal Approach (2020): https://www.mdpi.com/2076-3417/10/13/4619
- Linearization of Dynamic Equations for Vibration and Modal Analysis of Flexible Joint Manipulators: https://www.sciencedirect.com/science/article/pii/S0094114X2100269X
- Comprehensive Modeling and Identification of Nonlinear Joint Dynamics for Collaborative Industrial Robot Manipulators: https://www.sciencedirect.com/science/article/pii/S0967066120300988
- Vibration Control of Industrial Robot Arms by Multi-Mode Time-Varying Input Shaping: https://www.sciencedirect.com/science/article/abs/pii/S0094114X20302925
- Vibration Mode and Motion Trajectory Simulations of an Articulated Robot by a Dynamic Model Considering Joint Bearing Stiffness: https://www.jstage.jst.go.jp/article/ijat/15/5/15_631/_article/-char/en
- An Experimental Study of Nonlinear Stiffness, Hysteresis, and Friction Effects in Robot Joints with Harmonic Drives and Torque Sensors: https://journals.sagepub.com/doi/10.1177/027836499701600207
- An Adaptive Trajectory Vibration Suppression Method for Robots Considering Pose-Dependent Dynamics: https://www.sciencedirect.com/science/article/pii/S0736584526002772

## 6. 本地交接
建议路径 research/ch04_ch06_joint_modal_simplification_v0.2.md。关联第四章4.2–4.6，第六章6.2–6.6；原目录不改。登记公开文献至 03-literature/reference_index.csv。TODO：确认关节传感器、实际伺服结构、负载惯量数据、目标频段及工艺阈值；完成文献原文复核、模型辨识、求解和实验。未访问或修改本地工程；未处理企业内部资料。版本改动：由通用刚柔模型收敛为关节柔性主导模型，并明确力矩代理的适用边界。
