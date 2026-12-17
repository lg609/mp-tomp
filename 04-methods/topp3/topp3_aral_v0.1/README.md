# ARAL TOPP3-GridDP V0.1

2026-12-09 | 博士论文第三章 3.3.3–3.4.5 | 内部科研原型，非产品发布版本。

## 1. 范围及文件

独立 C++17 实现，保留原 ARAL 的 MVC、Capability、后向可控集、前向状态选取、时间轮廓与插补概念。没有复制原库私有代码、头文件或机器人参数，不修改现有二阶 TOPP。无第三方库依赖。

- `velocity_profile_topp3.hpp`：公开数据结构、约束及 profile 接口。
- `util_capability3.cpp`：MVC、二阶和三阶局部能力映射。
- `velocity_profile_topp3.cpp`：状态网格、区间运动模型、后向可控集与价值函数、前向提取、段内复核、时间/位置查询。
- `test_topp3.cpp`：解析和假设模型算例，失败、超时、资源上限、插补测试；输出 `curved_profile.csv`。
- `test_results.txt`：当前容器实际编译运行输出，不是实机数据。
- `source_review.md`：源代码审查与迁移建议。

## 2. 数学模型

使用全局相位 s（不要求归一化），v=sd≥0，a=sdd，x=v²，j=sddd。内部正速段令 w=da/ds，j=sqrt(x)*w，x'=2a。恒 w 的段内模型为

```
a(u)=a_i+w*u
x(u)=x_i+2*a_i*u+w*u²
x_(i+1)=x_i+h*(a_i+a_(i+1))
w=(a_(i+1)-a_i)/h
```

令均匀路径步长 h，a 网格间距 da=max_sdd/K，x 网格间距 dx=h*da/2，a_i=k_i*da，x_i=m_i*dx，内部整数状态转移为 `m_next=m+2*(k+k_next)`。不用把连续后继状态四舍五入到最近节点。对每个候选边复核相位速度/加速度/jerk 的解析极值（移动边界三次 x 用保守 jerk 上界）及各物理约束采样点。

静止启动首段和静止结束尾段采用解析恒正时间 jerk（末段加速度为负，向零恢复）。首段 x1=3*h*a1/2，j=2*x1^(3/2)/(9*h²)，T=3*h/sqrt(x1)；末段 a_left=-2*x_left/(3*h)。对应整数约束 `m=3*k`（启动）及 `m=-3*k`（停止）。非零速度首尾段使用 x 的三次 Hermite 插值匹配 (x,a)，不改变边界速度与加速度。零速且非零加速度、内部停车、路径不连续、反向及在线接续均不在当前支持范围。

局部约束：

```
lo <= A*a+B*x+C <= hi
lo <= A*j+v*(B*a+C*x+D) <= hi
```

其中三阶式亦等价于 v*(A*w+B*a+C*x+D)。关节加速度行 (q',q'',0)，关节 jerk 行 (q',3q'',q''',0)。刚体动力学 tau=M_p*a+C_p*x+g_p，力矩变化率行 (M_p,M_p'+2*C_p,C_p',g_p')。注意结构体里的 `M,C,g` 是已经映射至路径空间的向量，不是关节惯量矩阵。所有系数与相位单位必须一致；摩擦、驱动降额、功率、电气、振动未实现。上下界在原始物理单位内定义，常规 joint limits 为对称正限值。非对称限制可直接提供 `Capability` 约束行。额外相位 v/a/j 限值是用户显式输入，既决定网格域，也构成额外约束；不能误认为它们自动等价于机器人关节限制。默认值只是示例参数。

后向计算 `V_i(z)=min_{feasible edge}[T_edge+V_(i+1)(z_next)]`，有限 V 表示对应离散可控状态。存储最优后继索引。从实际起点连接到第一层，再沿 policy 提取前向轨迹。这里并不计算完整的前向可达集，而是提取最短路径。相同候选边、数值积分代价、采样约束和收紧规则下 DP 得到有限图最优解；不具备连续问题全局最优性证明。密集复核不构成一般连续域的安全证书，复核失败直接返回，不自动放宽约束或宣称无物理解。

## 3. 构建与调用

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
```

独立运行 `test_topp3` 可查看每项求解时间与曲线 CSV。`pva()` 拒绝范围外时间；`step()` 按增量推进且在末端饱和，`reset()` 清零游标。`lookUpTable()` 和 `pva()` 共享同一段模型。内部时间积分使用自适应 Gauss 8 点求积及二分逆映射（研究版，不适合直接假定 1ms 实时性能）。节点 jerk 可跳变，速度、加速度连续。结果失败时对象的旧轨迹被清空，集成时应在候选对象上求解，并仅在成功且额外工程校验通过后切换；不能将此原型当作安全停止或回退模块。

```cpp
#include "velocity_profile_topp3.hpp"
using namespace ARAL::plan::topp3;
VelocityProfileTOPP3 profile;
Options o;
o.intervals=24; o.acceleration_bins=18;
o.max_sd=2; o.max_sdd=5; o.max_sddd=10;
JointLimits limits{{2},{5},{10},{},{}};
auto capability = [&](double s) {
    JointPathPoint p;
    p.rs={1}; p.rss={0}; p.rsss={0}; // q(s)=s
    return calStaticMVC(p,limits);
};
auto result=profile.computeTimeStamps(0,1,{0,0},{0,0},capability,o);
if(result){ PathPVA p; profile.pva(result.duration/2,p); }
```

## 4. 对接 ARAL 的建议

1. 通过 `PathComposite` 的全局相位查找同一连续逆解支，获取实际 q(s)、q'(s)、q''(s)、q'''(s)。关节路径直接从样条链式求导；笛卡尔路径若为冗余臂，必须从选定的连续关节路径求导，不能简单把 `jac_inv.solve(rs)` 当成实际 IK 导数。所有导数按同一全局 s；局部样条参数 u 需要链式转换。接缝满足 C² 和分段有界三阶导数，当前实现的单值采样接口默认 C³，分段接缝应在适配层明确处理双侧值或分段求解。
2. 将现有静态 MVC 及路径导数送入 `CapabilityProvider`；若有动态边界变化应固定本次求解的模型快照。安全平面等限速可以提供 MVC，但当前均匀网格及有限采样不能保证捕捉窄区间，未经连续验证不得用于安全功能。
3. 从逆动力学分离路径系数，例如 M_p=M(q)q'，g_p=ID(q,0,0)，C_p=ID(q,q',q'')-g_p。该分离假定刚体动力学及速度齐次二次项、固定负载。需先核对 ARAL 的偏置项、重力和摩擦语义；不要直接把 `M[i]` 当 M_p。导数建议解析或自动微分，数值差分需有步长和误差验证。
4. `computeTimeStamps()` 对应原 `calStaticMVC -> topp -> calMoveDuration`；`pva/step/lookUpTable` 对应原 profile 查询。删除新模块内的 `maxdA_limit`、二分速度回退、后处理样条、三角形零速回退。旧的 `bound={v0,a0,vN,aN}` 顺序可直接映射；不使用旧 `sdd_r` 的两倍加速度约定。
5. 首版不要替换线上原二阶求解器。先建立离线 adapter，用脱敏路径验证导数、约束口径、插补误差。后续再对接 `clone`、`splitVelocityProfile`、运动时长、速度比例、重规划、停车与实时预计算时间表。

## 5. 算例、复杂度和局限

解析基线：单轴 q=s，L=1 rad，J=10 rad/s³，速度/加速度上限 2 rad/s 和 5 rad/s² 均不激活。理论 T=(32L/J)^(1/3)=1.4736126 s。24段/18正向加速度格 T=1.56118146 s；40段/24格 T=1.58525486 s。网格非嵌套、首尾弧受限、加速度量化与速度平方量化耦合，细网格结果不一定更优。该结果不证明网格收敛。可以在固定图上增加边或构造嵌套网格以改进理论性质。双关节曲线 q=(s,0.15 sin(2πs))，常数对角惯量和假设重力，测试包括 q' 为零的位置；动力学系数是人为构造模型，不是 ARAL 机器人参数。另有非零起止速度/加速度测试。`test_results.txt` 的最大比值来自 2001 个时间样本；同时求解器对每段做 129 个空间点复核（默认）。

时间复杂度上界 O(N*Nx*Na²*C)，内存 O(N*Nx*Na)，其中 C 为候选边校验和积分成本（随约束数量、采样和积分深度变动），Nx≈vmax²/(h*da/2)，Na=2K+1。故同时加密 h 与 da 会显著增大计算开销。本次求解时间为容器单次测试观测值，不是最坏时延。资源预算和超时仅为协作式保护，回调和积分内部不可抢占。

TODO：非均匀空间网格、必要停车、可控集多边形内近似或 SLP/SOCP、连续域约束证书、局部细化失败重试、热启动、硬实时插补、模型误差与实际控制器回放。离散 DP 是算法基线，不宣称新增理论创新。现有第三方三阶算法和独立最优控制解应纳入后续对比。

## 6. 科研归档

建议 `04-methods/topp3/topp3_aral_v0.1/`。关联博士论文第三章 3.3.3–3.4.5，测试 CSV 为合成模型数值结果，建议本地按实验管理规范登记，不编造实验编号。依据 `phd-thesis-workflow 1.1.0`（2026-12-06）、当前上传的两个源码及审查报告。仅在容器中完成独立编译、单元测试及 CTest；未访问本地 Git、完整 ARAL 头文件或实机。不要直接覆盖原库，保留旧版本和失败样本。内部审查与源码包未经授权不对外发布。
