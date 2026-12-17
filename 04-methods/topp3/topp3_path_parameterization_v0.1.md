# TOPP3 统一路径参数与关节路径导数 — V0.1

研究归属：3.3.1、3.3.2、3.4.1、3.4.3。建议目录：04-methods/topp3/。内部研究笔记；依据 phd-thesis-workflow 1.1.0、当前上传的 velocity_profile_topp.cpp（1200–1213、548–589 行）、util_capability.cpp 及数学链式法则。公开基础参考：Lynch & Park, Modern Robotics, ch.9, https://modernrobotics.northwestern.edu/nu-gm-book-resource/9-1-and-9-2-point-to-point-trajectories-part-1-of-2/ 。以下是设计建议和数学推导，未完成 ARAL 集成测试。

## 1. 区分路径空间与参数
TOPP 只需要固定关节曲线 q(s) 和正向标量时间律，不要求 s 是弧长。MoveJ 可用归一化进度或关节弧长，MoveL/C 可保留原笛卡尔进度。对严格单调、正则的重参数化且全部物理约束及边界一致，连续时间最优问题等价；离散模型精度与条件数可能不同。

## 2. 统一关节导数
设 x=sd²、a=sdd、w=da/ds，内部 sd>0。qdot=q_s sqrt(x)，qddot=q_s a+q_ss x，qjerk=sqrt(x)(q_s w+3 q_ss a+q_sss x)。MoveJ: q(u)=q0+Δq u，u∈[0,1]；q_u=Δq，q_uu=q_uuu=0。若 s=Lq u，Lq=||Δq||，则 q_s=Δq/Lq，后两项为零（非零长度）。

笛卡尔路径采用同一表达坐标系和同一参考点下的几何 Twist r(s)，J(q) q_s=r；求导得 J q_ss=r_s-J_s q_s；J q_sss=r_ss-2J_s q_ss-J_ss q_s。满秩方阵可直接解；冗余/奇异情况须保持实际固定逆解分支，不能用独立伪逆替代实际 q(s) 的导数。J_s=D_qJ[q_s]，J_ss=D_q²J[q_s,q_s]+D_qJ[q_ss]。已有 ARAL rs/rss 若确为相位 Twist 与其空间导数，可在 sd=1、sdd=0 下利用现有接口计算前两阶；第三阶用解析微分或对 q_ss 的受控差分。坐标系、工具与参考点一致；如果使用体坐标 Twist 或欧拉角导数，需验证导数约定，不可直接混用。

## 3. 若需要关节弧长
已选定逆解分支 Q(u) 后，取固定对称正定权 W，rho(u)=sqrt(Q_u^T W Q_u)，s(u)=∫_0^u rho(ξ)dξ。可由连续 IK 样本累积加权弦长近似，必要时积分并构建单调反查。rho>0 时：
- q_s=Q_u/rho
- q_ss=Q_uu/rho²-Q_u rho_u/rho³
- q_sss=Q_uuu/rho³-3 Q_uu rho_u/rho⁴+Q_u(3 rho_u²/rho⁵-rho_uu/rho⁴)
- rho_u=Q_u^T W Q_uu/rho；rho_uu=(Q_uu^T W Q_uu+Q_u^T W Q_uuu)/rho-(Q_u^T W Q_uu)²/rho³。
近零 rho、路径重复点、逆解分支跳跃必须显式处理。角度解包裹、混合关节量纲以及权重需要定义。MoveJ 的 TCP 平移弧长可能为零（纯腕部旋转）；位置姿态组合尺度需引入特征长度，不可无量纲说明地直接相加。FK/IK 变换不意味着两种弧长数值相等。

## 4. 复合路径的全局坐标
每段原参数 u_k∈[0,1]，全局 s=S_k+L_k u_k，L_k>0；q_s=Q_u/L_k，q_ss=Q_uu/L_k²，q_sss=Q_uuu/L_k³。若原生局部坐标 l_k∈[0,lend]，取 s=S_k+c_k l_k，c_k=L_k/lend。局部 v、a、j 均乘 c_k；全局速度平方乘 c_k²。已有局部相位可保留；混合段建议明确尺度，可使用共同的无量纲进度或归一化加权关节长度选择 L_k（不等于严格弧长参数化）。
连接处必须校验 q、q_s、q_ss 的左右极限：共享连续 v,a 时，Δqdot=Δq_s v，Δqddot=Δq_s a+Δq_ss v²。非零速度下，常见充分条件为 q、q_s、q_ss 连续，q_sss 分段有界。切向/曲率不匹配时，修复交融或重参数化；不能修复则在该处施加适当停点（通常 v=a=0）。仿射比例无法修复不同方向的切向，也不能普遍修复曲率。

## 5. 建议 ARAL 数据层
保留原有 PathComposite/PathValue 及插补几何路径，新增 JointPathDerivatives{q,qs,qss,qsss} 与全局坐标映射。所有导数针对同一 s。复用 Jacobian 及动力学；TCP 线速度上限可换算为 sd≤Vmax/||J_v q_s||，角速度类似。纯关节与笛卡尔采用统一能力行。
不要将拟合的关节样条直接替代原 MoveL 几何路径，除非重新验证 TCP 误差；若仅用于导数估计，规划与实际插补须保持同一分支并验证误差。可用非均匀网格局部多项式或对 q_ss 中心差分作原型，并检查步长收敛、边界单侧导数、奇异区和交融左右极限。

TODO: 本地核对 PathValue::rs/rss 定义与 pl 归一化、PathComposite 全局长度/lookup、JacInv 阻尼/冗余策略、Jacobian 导数函数坐标系；用相同物理路径及边界比较两种参数化，记录 TCP/关节误差、速度/加速度/Jerk 余量、求解时间和网格收敛。未修改原库，未实机验证。
