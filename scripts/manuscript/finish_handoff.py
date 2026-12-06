from pathlib import Path
import csv,json,re,os,hashlib,difflib,collections
R=Path.cwd();PK=R/'01-thesis/论文思路';OUT=R/'03-literature/pending';TODAY='2026-12-06'
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def save(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.rstrip()+'\n',encoding='utf-8',newline='\n')
def rows(p):return list(csv.DictReader((R/p).open(encoding='utf-8-sig')))
def csvsave(p,data,fields=None):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fields or list(data[0]));w.writeheader();w.writerows(data)
def page(p,title,body,typ='summary'):
 save(p,f'---\ntitle: {title}\ncreated: {TODAY}\nupdated: {TODAY}\ntype: {typ}\ntags: [phd, dissertation, motion-planning]\nsources: ["01-thesis/论文思路/HANDOFF.md"]\n---\n\n# {title}\n\n'+body)
# Task input table is transcribed directly from HANDOFF.
h=read(PK/'HANDOFF.md');tasks=[]
for line in h.splitlines():
 if re.match(r'\| P[012] \|',line):
  a=[x.strip() for x in line.strip('|').split('|')];tasks.append(dict(task_id=a[1],chapter={'DYN':'3','VIB':'4','ELE':'5','LRN':'6','INT':'7'}[a[1][:3]],category='硬件参数/实验输入',priority=a[0],description=a[2],acceptance=a[3]+'；提供来源、单位、版本与测量条件',status='待补资料',source='01-thesis/论文思路/HANDOFF.md'))
more=[('TH-V01','4','理论证明','P0','固定非负归一权重下标量整形保路径、单调性和端点条件','列明延拓和路径光滑性，给出证明与数值反例边界'),('TH-V02','4','理论证明','P0','曲线路径及时变模态下残振约束和高阶导数','保留曲率项与时变权重/延时导数，核退化为LTI时的条件'),('ALG-V01','4','算法实现','P0','标量进度整形与时间域增广配点原型','一条曲线路径、两组模态；检查全路径速度力矩及端点，记录最坏耗时'),('EXP-V01','4','实验任务','P0','比较原TOPP、逐轴整形、标量整形和联合优化','同路径同精度同负载，记录轮廓误差、运动及稳定时间和失败次数'),('TH-V03','4','理论证明','P1','稳定终端集合与窗口稳定判据','区分冻结构型无扰动椭球和时变有扰动系统，证明或提供保守界'),('TH-E01','5','理论证明','P0','母线能量平衡与动态电气输入可行域','明确功率符号、支路测点、损耗、守卫、饱和及初值；核量纲'),('TH-E02','5','理论证明','P0','临界缺能量、电压边界与可控域递推','区分必要/充分条件；明确混杂模式、采样间越界和终端可行性'),('ALG-E01','5','算法实现','P0','供电/制动混杂预测与保守可控集原型','小型模型参考解；密网格积分校验；记录不可行与回退案例'),('EXP-E01','5','实验任务','P0','供电阶跃与再生转耗电同步测试','依硬件批准方案，独立测试集核电压最值、恢复时间和能量误差'),('TH-U01','2/6','理论证明','P1','约束增多、参数集合收缩与最优时间包含关系','相同模型初终态及控制空间；说明模型更新和退化后包含关系失效条件'),('TH-U02','6','理论证明','P1','鲁棒递归可行性与模型更新','终端鲁棒不变集、真实参数包含和序列移位，混杂守卫另证'),('ALG-D01','3','算法实现','P0','在线时间缩放及三阶TOPP接口','一至三阶路径导数、奇异点、离散步长、约束单位与实时预算'),('EXP-L01','6','实验任务','P1','参数漂移和未知工况独立校准验证','训练/校准/测试按工况隔离，报告覆盖、最坏误差、回退次数'),('EXP-I01','7','实验任务','P1','联合约束消融与工业任务','振动单项、电气单项、联合及鲁棒更新，统一初值和精度'),('LIT-01','3/4/5/6','文献核验','P0','优先核D07/D10/V05/V11/E01/L13/L14及D03冲突','核出版社和原文，记录题名、作者、DOI、版本，禁止以有限检索声称首次'),('LIT-02','5','文献核验','P1','扩充公共母线动态、混杂可达性和电压约束检索','区分电机端电压、再生能耗和公共母线状态约束，形成差异矩阵')]
for i,ch,cat,pri,desc,acc in more:tasks.append(dict(task_id=i,chapter=ch,category=cat,priority=pri,description=desc,acceptance=acc,status='待开展',source='01-thesis/论文思路/博士论文思路.md'))
csvsave('research/experiment_tasks/handoff-tasks.csv',tasks)
body='所有条目为待补或待开展。P0 优先完成；输入模型和硬件参数未核前，只开展明确标记的离线方案。\n\n|编号|章|类别|优先级|任务|验收|状态|\n|---|---|---|---|---|---|---|\n'+'\n'.join('|'+ '|'.join(t[k].replace('|','/') for k in ['task_id','chapter','category','priority','description','acceptance','status'])+'|' for t in tasks)
body+='\n\n## 原TODO对照\n\n'+h.split('## 2. 原稿18处 TODO 处理台账')[1].split('## 3.')[0]+'\n\n[交接来源](../../01-thesis/论文思路/HANDOFF.md) · [章节材料](../../motion-planning-home.md)'
page('research/experiment_tasks/handoff-tasks.md','V1.1 理论、实验、硬件及算法任务',body,'query')
# Source comparison notes.
a=read(R/'archive/2026-12-06-handoff/pre-import/01-thesis/论文思路/博士论文思路_2.md');b=read(R/'archive/2026-12-06-handoff/pre-import/01-thesis/论文思路/博士论文思路.md')
page('01-thesis/revisions/handoff-comparison.md','原稿与V1.1差异核查','《博士论文思路.md》自标V1.1；《博士论文思路_2.md》保留18个原TODO，作为原稿候选比对。其与先前《思路1.md》的字节一致性只能通过先前发行摘要辅助核对，不重命名为作者确认的主稿。\n\n原稿 '+str(len(a.splitlines()))+' 行，V1.1 '+str(len(b.splitlines()))+' 行。新增内容按原TODO整理，原目录和题名保留。完整差异见 [逐行比较](handoff-v1.1.diff)。\n\n新增在线时间缩放、三阶TOPP、模态到TCP映射、增广振动约束、保路径标量整形、混杂电源制动模型、能量临界及可控域、长期漂移与校准、统一可行域拟证明命题和分章验证矩阵。\n\n原件文本与Git初态保存在 archive/2026-12-06-handoff/pre-import。没有提交可作为历史基线。导入文件均保留，图像转移至统一图库并改相对链接。\n\n保路径属于指令几何性质，不能据此推断实际轮廓精度或零残振。优化原型仍待实现。出版社记录核查已发现D03所附DOI指向V05，见待核库。\n\n[任务清单](../../research/experiment_tasks/handoff-tasks.md) · [首页](../../motion-planning-home.md)')
# Additional chapter experiment matrix comes from source exact block.
source=read(PK/'博士论文思路.md');mat=source.split('#### 仿真与实机实验是否必要？逐章最小证据链（原TODO15b）')[1].split('# **七、')[0]
page('05-experiments/protocols/handoff-validation-matrix.md','V1.1 分章仿真与实机验证矩阵','方案待执行；未产生实验结果。\n\n'+mat+'\n\n[研究任务](../../research/experiment_tasks/handoff-tasks.md) · [首页](../../motion-planning-home.md)','experiment')
print(len(tasks),'tasks')
