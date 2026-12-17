# 第四章研究设计：结构振动约束下的协作机器人时间最优运动规划方法

版本：V0.1（2026-12-11）｜性质：公开文献调研与拟研究方案，非已验证成果。
依据：phd-thesis-workflow 1.1.0（2026-12-06），thesis_research_context.md、academic_integrity.md、experiment_data_management.md、chatgpt_codex_collaboration.md。建议归档 research/，参考文献条目经核验后登记 03-literature/reference_index.csv；模型与算法进入 04-methods/，实验进入 05-experiments/。不修改既有主稿。

## 1. 选题定位
保持已定第四章题名。主线：构型相关闭环模态响应建模 → 运动激励映射 → 过程与终端约束 → 增广状态动态可行域 → 固定路径最短稳定到位规划。传统整形作为相消理论来源、初值或对照，不要求必须作为后置滤波器。限定原始指令路径不变，不宣称实际弹性变形为零。第四章研究名义模型，第六章研究不确定性及学习更新，第七章联合验证。

## 2. 核心文献与对照
| 文献 | 原始来源 | 相关性和边界 |
|---|---|---|
| Springer, Gattringer, Staufer. On time-optimal trajectory planning for a flexible link robot (2013) | https://doi.org/10.1177/0959651813500486 | 固定路径、弹性广义力及导数约束、实验；直接近邻，不能宣称首次柔性振动时间最优规划 |
| Palleschi et al. Time-Optimal Trajectory Planning for Flexible Joint Robots (2020), RA-L | https://doi.org/10.1109/LRA.2020.2965861 | 2R 柔性关节、路径参数化及电机/弹性力矩约束，非凸优化；原文预印本 https://www.diag.uniroma1.it/~labrob/pub/papers/RAL_2020_TimeOptimalFlexibleJoints_PreprintXplore.pdf |
| Lau & Pao. Input shaping and time-optimal control of flexible structures (2003), Automatica | https://www.sciencedirect.com/science/article/pii/S0005109803000244 | 特定 LTI 系统下最短时间整形与最优控制等价；终端相消不是新概念 |
| Brückmann et al. Optimal control approach for trajectory determination to suppress residual frame vibrations of delta robots in pick and place tasks (2026), MMT | https://doi.org/10.1016/j.mechmachtheory.2025.106302 | Delta 机架残振、路径及运动规律联合优化、配点、实验；固定路径串联机器人为区别 |
| Thomsen et al. Vibration control of industrial robot arms by multi-mode time-varying input shaping (2021), MMT | https://doi.org/10.1016/j.mechmachtheory.2020.104072 | UR5e 模态图谱、多模态时变整形；优先复现建模与对照 |
| Time-varying input shaping technique applied to vibration reduction of an industrial robot | https://doi.org/10.1016/j.conengprac.2004.02.009 | 构型和负载变化、六轴机器人验证 |
| Sun et al. An adaptive trajectory vibration suppression method for robots considering pose-dependent dynamics (2026 DOI), RCIM | https://doi.org/10.1016/j.rcim.2026.103457 | GPR 模态预测、分段整形；数据驱动部分与第六章对照；卷期待核 |
| Béarée & Olabi. Dissociated jerk-limited trajectory applied to time-varying vibration reduction (2013), RCIM | https://doi.org/10.1016/j.rcim.2012.09.014 | 时变模态与分阶段 jerk 设计，三轴实验 |
| Kim & Croft. Preshaping input trajectories of industrial robots for vibration suppression (2018), RCIM | https://doi.org/10.1016/j.rcim.2018.05.009 | 最优 S 曲线、鲁棒及动态 ZV，零附加延迟条件；先进整形对照 |
| Sencer & Tajima. Frequency optimal feed motion planning in computer numerical controlled machine tools for vibration avoidance (2017) | https://doi.org/10.1115/1.4034140 | 直接优化加速度频带能量，机床实验；频域约束参考 |
| Tajima et al. Velocity Profile Generation for Industrial Robots Considering Natural Frequency Variations (2026), IJAT | https://doi.org/10.20965/ijat.2026.p0175 | 加减速阶段频率区别，FIR 与 jerk 曲线，仿真 |
| A Near-Time-Optimal Trajectory Planning Under Torque and Jerk Constraints for Industrial Robots on Fixed Paths (2025 online), TASE | https://doi.org/10.1109/TASE.2025.3642937 | 固定路径力矩+jerk 约束，六轴实验；第三、四章对照 |
| A Terminal Residual Vibration Suppression Method of a Robot Based on Joint Trajectory Optimization (2024) | https://doi.org/10.3390/machines12080537 | 动力学辨识、配点、关节轨迹优化 |
| Improved subspace modal identification of industrial robots | https://doi.org/10.1002/rob.22158 | 多构型实验模态辨识 |
| Estimating pose-dependent FRF in machining robots using multibody dynamics and Gaussian Process Regression | https://www.sciencedirect.com/science/article/pii/S0736584522000424 | 混合 FRF 建模，参考第六章 |
| Double S trajectory planning method for industrial robots with frequency-domain shaping (2026) | https://doi.org/10.19287/j.mtmt.1005-2402.2026.06.007 | 国产工业机器人频域双 S，工程对照 |
| On the structure of the time-optimal path parameterization problem with third-order constraints (2017) | https://doi.org/10.1109/ICRA.2017.7989084 | TOPP3，高阶约束求解基础 |

证据说明：公开期刊页面、摘要、机构库记录及部分全文；Palleschi 预印本文本可读但截图调用失败，Tajima HTML 全文可读。其余多篇全文未能访问，不能据此确认不存在相似算法。需补查 WoS/Scopus/IEEE/CNKI 与前向引文，逐项核作者、卷期页码、约束细节和实验条件，非正式查新报告。

## 3. 拟研究数学模型
设指令路径 q(s)，s∈[0,1]，v=ds/dt≥0，a=dv/dt，u=da/dt。qdot=q'v，qddot=q'a+q''v²，qjerk=q'u+3q''va+q'''v³。现有力矩、功率、动量及 jerk 约束作为 U_m(s,v,a)。

以闭环受迫小扰动为对象，在一致物理坐标或经对齐的降阶基底中构建 z_dot=A(s,v,a,p)z+B_a(s,p)a+B_b(s,p)v²+d(s,v,a,p)。z 表示模态位移与速度或辨识得到的一致状态；p 为负载质量、质心等。对于冻结、质量归一化、可忽略耦合的模态，有 ηddot+2ζω ηdot+ω²η=f，f 可由运动惯性激励/力矩残差映射得出；不可将二者无条件相加。若基底 Φ(q) 随构型变化，需计入 Φdot、Φddot 耦合或验证冻结近似有效。静态重力平衡变形和振动偏差分开，闭环增益/滤波器固定并记录。

输出 e_v=C(s)z+D(s)w（按辨识模型），过程约束取 TCP 弹性偏差、带限振动加速度等。频率、阻尼之外必须辨识输入参与系数、输出振型/残量，并检验相位预测。固定频率 LTI、零初态及输入结束时，残余复振幅与 ∫ exp[(-ζω+jω_d)(T-t)] f(t)dt 有关；LTV 使用状态转移矩阵 z(T)=Ψ(T,0)z0+∫Ψ(T,t)B(t)w(t)dt，不用瞬时 FFT 零点代替响应约束。

质量归一化单模态能量 E=0.5(ηdot²+ω²η²)。其导数为 -2ζωηdot²+ηdot f+ωωdotη²。若 f=b_a a+b_b v²+d，可由 E_dot≤κ(Emax-E) 得到关于 a 的仿射不等式（冻结耦合近似且 ωdot=ω'(s)v）；能量上界不等于任意实际位移上界，阈值需从输出约束保守映射。ηdot=0 或 b_a=0 时不能除零；可能无约束或无可行解。a 是 jerk 系统状态，不能瞬时跳变。对 u 采用离散预测或高阶屏障，逐段验证。

增广 X=(s,v,a,z)。以 u 为公共输入，U=U_m∩U_v；U_v(X)={u: 预测区间过程振动约束满足且存在终端可行后续}。区分一步可行与全程可行。固定路径内 v>0 时可令 b=v²，db/ds=2a，da/ds=u/√b，dz/ds=(Az+B_a a+B_b b+d)/√b；静止端点和停留用时间域处理。

稳定终端：s=1,v=a=0，围绕终点静态平衡 z_f=0，若终点稳定 A_f，取 P>0 满足 A_f^T P+P A_f=-Q，终端椭球 z^TPz≤ρ 且对所有椭球内状态满足位置/速度/振动输出阈值。名义自由衰减下该集合正不变。存在持续扰动则需要鲁棒集合或误差裕量，留第六章。以 T_task=T_move+T_settle 为目标，若要求连续保持 τ_hold，明确计时是否含 τ_hold。可显式优化等待时长，或者采用终端椭球作为无需额外等待的保守子问题。不能把最短运动时间等同于最短任务时间。

## 4. 算法路线
A：基线现有 TOPP + 固定/构型相关 jerk 限制，传统 ZVD，构型时变整形，以及在单调路径进度 s(t) 上整形的公平对照（重新检查机械约束）。
B：离线名义最优控制参考；在时间域多重打靶或直接配点，变量 Δt_k、s_k、v_k、a_k、z_k、u_k；min sum Δt_k (+ dwell)，约束状态转移、过程输出、终端椭球及机械边界。现有 TOPP 暖启动，若不满足振动约束需可行性恢复。IPOPT/CasADi 等局部 NLP 不保证全局最优；多初值与网格收敛，机械-only 最优值可作下界（仅在对应问题与全局最优确立时）。
C：工程快速求解：沿 TOPP 轨迹计算模态预测和灵敏度，局部 SQP/SCP 更新时标（可用短窗口及稀疏结构），信赖域控制线性化误差，精确模型重新积分及约束验证，维护已验证的备用轨迹；在线重规划需终端可控域与可行后续，不仅调整 jerk 上限。若初始可行轨迹缺失或当前振动过大，不保证任意状态存在可行解。报告计算时间分布、最坏耗时、超时和回退。1 ms 插补与优化刷新频率分开，勿预设实时性。

## 5. 章节结构（保持原三级目录框架）
4.1 引言与已有成果差距；4.2 刚柔耦合与激励、构型/负载相关模态；4.3 实验辨识、模态图谱、一致降阶状态与相位预测；4.4 频域激励、模态状态过程约束、残余振动终端集合、动态可行域；4.5 振动相消条件嵌入 TOPP、时变状态传播与求解、最短稳定到位、可行性与最优性层次；4.6 仿真与实机；4.7 小结。建议将原 4.5.2 “输入整形与轨迹时间参数的联合优化”细化为“振动相消条件与轨迹时间参数的统一优化”，须作者确认后回写。

## 6. 实验方案
VIB-A 模态辨识：固定控制增益，选折叠/半伸展/伸展及不同高度、负载；锤击 FRF 加多关节安全小幅扫频/多正弦激励。前者测外力到输出，后者辨识指令到输出，不能互代。末端三轴 IMU/加速度计、关节位置速度、电机电流/力矩、外部位移/激光跟踪（若可用）。以 1–3 个可观可控主模态为初始候选，独立轨迹检验幅相、预测峰值和残振。采样与抗混叠按最高目标频率选取；以 10–20 倍为初始工程建议，实际刷新、同步和传感带宽必核。
VIB-B 机理反例：同构型同 (s,v,a) 不同历史模态相位，比较相同后续 jerk 的响应；同一 jerk 上限不同运动时间/激励频谱；静态冻结模型 vs 构型时变耦合模型。
VIB-C 规划对比：S 曲线、刚体 TOPP、第三章 jerk/力矩/功率约束 TOPP、TOPP+ZVD、时变整形、路径进度整形、构型 jerk 调度、仅终端约束、过程+终端约束、快速求解 vs 离线 NLP。相同路径、初态、负载、速度与执行器限制；整形后复查约束。
VIB-D 实机：短程点到点、长程大构型变化、MoveL/圆弧、连续任务非零初始振动；留出构型/负载测试。每工况先进行安全低速试验；建议 5–10 次重复作为初期方案，按方差/统计功效调整。指标：T_move、T_settle、T_task、过程峰值/RMS、终端残振峰值、轮廓误差、最终位置误差、机械约束违反率、求解时间/失败次数。阈值来自真实工艺指标和传感噪声，不编造。

## 7. 阶段任务及待核项
1. 模态可预测性是第一道门槛：TODO 真实机器人振动频率、输入输出映射、控制闭环、可用测量及激励带宽。
2. 单模态→固定双模态→构型时变；完成 OCP 与历史相位反例。
3. 对照先进整形、动态 jerk，获得时间-振动可行边界及快速求解方法；TODO 连续约束、终端可行、算法收敛和最优性证明。
4. 实机复核、统计与独立测试。TODO 全文查新、正式文献表、参数和所有性能数据。

仅使用公开文献和已提供项目研究框架，未访问或改动本地 Git、企业参数和真实实验数据。本文无仿真或实机结果；建议本地 Codex 检查 git status、保留原文件、登记版本和索引并实现算法。暂不自动提交或推送。
