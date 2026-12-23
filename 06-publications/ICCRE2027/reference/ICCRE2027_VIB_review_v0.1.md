# ICCRE 2027 振动辨识与输入整形投稿论证及实验任务书 V0.1

日期：2026-12-07；研究工作流：phd-thesis-workflow 1.1.0（2026-12-06）。归属：博士论文第四章 4.3、4.5.2、4.6。建议本地归档：publications/ICCRE2027/。来源：作者提供的研究论点 Markdown，及下列公开资料。状态：研究方案，未验证性能；对外公开须经授权。

## 投稿决策
- ICCRE 2027 香港生产力促进局，2027-05-07 至 09；投稿 2026-12-20，通知 2027-01-20，注册 02-10，终稿 02-15；常规注册含 6 页，学生早鸟 550 USD。官方：https://iccre.org/submission.html ，https://iccre.org/ ，https://www.iccre.org/registration.html 。未来收录未保证，未独立核实 2027 IEEE 官方会议编号。
- 北航 2024-03-01 出国参会资助规定第七条排除港澳台；这并非毕业出境条件。需向学院确认香港是否计入本人培养方案、会议级别、口头报告及作者署名要求。https://graduate.buaa.edu.cn/info/1201/9891.htm
- 建议继续原方向，限定在固定伺服参数、无接触、终点附近单主导柔性模态的点到点运动，优先完成可重复实机验证。若多模态不一致，则增加多通道辨识和拒识，不强行报告成功。不能证明广义时间最优。

## 推荐题名
Torque-Sensor-Based Identification of Residual Vibration Modes for Input Shaping of Collaborative Robots

## 科学问题与方法
1. 力矩和末端加速度共享闭环动力学极点，但模态残数及初始激励不同；两者主峰不必相同。电机侧速度低幅不等于不可观测。核对传感器位置、控制器状态、静态力矩和信号滤波。
2. 停止后用多关节去偏置力矩拟合共同衰减极点，y_j(t)=sum_r Re(c_jr exp(lambda_r t))+noise，lambda=-sigma+i omega_d。f_d=omega_d/(2pi)，zeta=sigma/sqrt(sigma^2+omega_d^2)。对 FFT 与阻尼正弦拟合或 Matrix Pencil 做比较，设置跨窗口、跨重复、信噪比及拟合残差的接受条件。方法不自动保证目标末端模态可观测。
3. 末端模态对应关系通过独立同步加速度数据验证。部署阶段仅使用机器人内置信号；如用加速度建立目标模态筛选规则，应声明需要一次性开发标定，不能称完全免外置传感器开发。
4. q2/q3 映射是限定工况的低维近似；训练和测试构型及轨迹分离。先在每段运动开始前按终点频率固定 ZV/ZVD，不直接在运动中逐周期变更延时。频率范围较大时比较稳健整形或拒绝更新。
5. 相同整形器、相同路径与速度约束下比较力矩参数和加速度参数。未整形、固定频率、加速度参考、单轴力矩 FFT、多轴力矩辨识至少按可用数据选取。对路径保持有要求时优先整形标量路径参数，重新核查速度、加速度、力矩及碰撞约束。
6. 指标：频率误差、阻尼误差/置信区间、拒识率、目标模态一致率、末端三轴带限 RMS/峰值、整形延时、运动时长、稳定等待与总任务时长。位置稳定须独立位移测量或经验证的对应指标，不能直接由加速度阈值推出。

## 最小实验矩阵（建议，不是已完成）
- 3x3 q2/q3 标定点；另选 4 个内部插值点及至少 2 个边界/变化工况；固定负载、腕部构型和伺服参数。第二负载或不同激励轨迹作为扩展。
- 标定每点 2 种激励方向，每种 5 次；测试每条件 5 次，随机或交错次序。先做 3 个代表构型的同步预实验，检查信号是否可用，再决定扩展规模。
- TODO：确认采样真实刷新、通道时间同步、传感器带宽及标定；收集实际波形；建立冻结的参数表、阈值、处理脚本和独立测试集；记录失败样本。原始数据只读保存 05-experiments/raw_data/，由本地 Codex 执行。
- 拟定投稿前关卡：12-10 检查可辨识性；12-14 完成主体实验；12-17 完成英文稿；12-19 内部审阅及投稿。若核心证据失败，不在稿件中声称有效或将未做实验留到终稿。

## 关键文献与证据状态
- Singer & Seering (1990), Preshaping Command Inputs to Reduce System Vibration. https://doi.org/10.1115/1.2894142 （题录/摘要）
- Hua & Sarkar (1990), Matrix pencil method for estimating parameters of exponentially damped/undamped sinusoids in noise. https://doi.org/10.1109/29.56027 （题录/摘要）
- Zhang & Furusho (1998), Control of Robot Arms Using Joint Torque Sensors. https://doi.org/10.1109/37.648629 （题录）
- Vibration Suppression for the Flexible Joint with Torque Sensor (2011). https://robot.sia.cn/en/article/id/1874 （期刊摘要；输出侧力矩反馈已知）
- Time-varying input shaping technique applied to vibration reduction of an industrial robot (2004). https://www.sciencedirect.com/science/article/pii/S0967066104000450 （摘要及引言；查表、负载适应已有先例）
- Kim & Croft, Preshaping input trajectories of industrial robots for vibration suppression. https://www.sciencedirect.com/science/article/pii/S0736584518300693 （摘要及部分正文）
- Thomsen et al. (2021), Vibration control of industrial robot arms by multi-mode time-varying input shaping. https://doi.org/10.1016/j.mechmachtheory.2020.104072 （摘要及引言；UR5e，加速度、惯量映射、多模态）
- Vibration Prediction of the Robotic Arm Based on Elastic Joint Dynamics Modeling (2022). https://doi.org/10.3390/s22166170 （摘要；电机电磁力矩预测振动，重点新增竞争文献）
- Shan et al. (2022), Residual Vibration Reduction of High-Speed Pick-and-Place Parallel Robot Using Input Shaping. https://doi.org/10.1186/s10033-022-00679-3 （期刊摘要及检索文本）
- Shi et al. (2025), Research on Active Suppression Methods for End-Effector Residual Vibration of Heavy-Load Collaborative Robots in Arbitrary Poses. https://doi.org/10.3390/app151810011 ; https://www.preprints.org/manuscript/202508.1394 （正式题录及预印本正文；CR16、加速度、构型负载映射）
- Kotaniemi et al. (2025), Data Driven Approach to Input Shaping for Vibration Suppression in a Flexible Robot Arm. https://doi.org/10.1109/RoboSoft63089.2025.11020930 ; https://arxiv.org/html/2506.14405v1 （预印本正文；加速度标定及插值）
- Nguyen & Park (2026), Design of an adaptive multi-frequency input shaping controller with a wide band for industrial robotic arms. https://doi.org/10.1007/s12206-026-0251-8 （期刊摘要）
- Transfer Learning and Adaptive Input Shaping-based Residual Vibration Suppression Method for 6-DOF Serial Robots (2026-10-30). https://ieeexplore.ieee.org/abstract/document/11758594 （摘要索引，待全文）
- An adaptive trajectory vibration suppression method for robots considering pose-dependent dynamics. https://doi.org/10.1016/j.rcim.2026.103457 （索引摘要，待全文）

## 边界与交接
检索为公开网页定向检索，非穷尽式数据库系统综述；不能宣称首次。原文 [4]、[5] 图4、[6] 编码器具体原句等仍须逐页核对。未获取原始机器人日志，不可评价真实频率、实际传感器特性或性能。未确认本人培养批次的学位条件。Codex 负责将参考文献登记至 03-literature/reference_index.csv，保留历史版本，生成 VIB 实验编号、数据字典和可复现分析；不要自动提交或公开内部数据。
