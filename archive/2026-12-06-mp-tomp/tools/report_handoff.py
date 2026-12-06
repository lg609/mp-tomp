from pathlib import Path
import csv,json,re,os,hashlib,collections
R=Path.cwd();P=R/'03-literature/pending';stats=json.loads((P/'import_stats.json').read_text(encoding='utf-8'));T='2026-12-06'
def save(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t.rstrip()+'\n',encoding='utf-8',newline='\n')
def page(p,title,body,typ='summary'):
 save(p,f'---\ntitle: {title}\ncreated: {T}\nupdated: {T}\ntype: {typ}\ntags: [phd, dissertation, motion-planning]\nsources: [01-thesis/论文思路/HANDOFF.md]\n---\n\n# {title}\n\n'+body)
page('03-literature/pending/README.md','V1.1 文献待核验库',f'''已导入176条候选，按规范化题名和已匹配 DOI 去重，未发现可安全合并的完全重复条目。保留176个原编号，不能用这个数量声称172篇正式文献目标已完成。

- [完整候选映射](reference_candidates.csv)和[去重候选表](canonical_candidates.csv)。
- [动力学D](D-candidates.csv)34条，[振动V](V-candidates.csv)47条（含1条专利线索），[电气E](E-candidates.csv)22条，[学习L](L-candidates.csv)73条。
- [题名与来源冲突](metadata_conflicts.csv)88条，[统计](import_stats.json)，[分方向精读路线](../reading_notes/handoff-v1.1-literature.md)。

78条通过Crossref题名相似度不低于0.96的元数据匹配，补入作者、DOI、首次出版、online及print日期、期刊或会议。仍待人工确认文献身份与版本，未全文审读。其余98条不填写未经核准的作者或出版字段。88条的原DOI所指题名不同，另有9条搜索候选未达阈值及1条404。原链接在source_url、原DOI线索在source_doi_hint保留，错误链接不写入确认DOI列。元数据原始响应见metadata_cache，供复核。

D03题名为凸优化路径跟踪，原链接实际是V05的Time-optimal and Smooth Trajectory Planning for Robot Manipulators，不能按该DOI合并两条。V05的在线日期2020-08-05与纸刊2021-01不同；L14在线2020-10-22与纸刊2021-12不同。请选择适用版本著录，保留两种日期。

优先审读D07、D10、V05、V11、E01、L13、L14，随后核V12专利及电气/混杂可控域线索。已比对arXiv、DLR和出版社的关键条目页面，不能据此宣称全文已获或方法已验证。

[Crossref DOI元数据接口](https://api.crossref.org/works) · [D07原文入口](https://arxiv.org/abs/1609.05307) · [D10机构页](https://elib.dlr.de/101288/) · [V05出版页](https://link.springer.com/article/10.1007/s12555-019-0703-3) · [E01预印本](https://arxiv.org/abs/1804.00311) · [L13预印本](https://arxiv.org/abs/1609.01387)

全文状态按已有预印本、PDF或机构入口标记，均未自动下载与审读。元数据中的PDF链接可用性尚未逐个核对。本地现有PDF仅有图册与规范，未将其误作论文全文。正式引文须在作者、版本、出处、方法和关键结论均核验后单独晋级。原始表保存在交接目录和archive快照。

后续仅查询公开文献题名与DOI。已保存返回结果，限制并发避免限流。可重跑scripts/analysis/enrich_handoff_references.py后执行build_reference_candidates.py再人工复核。正式索引03-literature/reference_index.csv中的候选全部标为待核，不允许直接输出为论文参考文献。

[[handoff-tasks]] · [[motion-planning-home]]''')
# Preserve old material index and append an inventory of active project materials.
idx=R/'90-sources/material_index.csv'
with idx.open(encoding='utf-8-sig') as f:rd=csv.DictReader(f);fields=rd.fieldnames;old=list(rd)
known={x.get('source_file') for x in old}
for p in sorted(R.rglob('*')):
 if not p.is_file() or p.suffix not in ('.md','.csv','.pdf','.pptx','.docx','.png','.svg','.yaml'):continue
 if any(x in p.parts for x in ('.git','.agents','.thesis-venv','.workflow-tests','archive','metadata_cache')) or p==idx:continue
 rel=p.relative_to(R).as_posix()
 if rel in known:continue
 h=hashlib.sha256(p.read_bytes()).hexdigest();old.append(dict(id='mat_'+hashlib.sha256(rel.encode()).hexdigest()[:12],origin='本地现有或本次V1.1导入',source_file=rel,sha256=h,version='V1.1-local-r1' if 'handoff' in rel or '论文思路' in rel else '保留原版本',chapter='',disclosure='本地使用，公开前审核',notes='内容身份见来源，未将方案认定为已完成成果'))
with idx.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fields);w.writeheader();w.writerows(old)
page('research/meeting_notes/handoff-import-report.md','V1.1 科研交接整理报告','''本轮工程整合版本为V1.1-local-r1，技能发行版本保持1.1.0。题名《协作机器人多物理约束时间最优运动规划方法研究》和七章加独立结论均保留。没有提交、暂存或推送。整理前仓库没有提交，所有文件为未跟踪状态，不能推断任何文件已获版本控制保护。

## 归档与修改

移动50个文件，包含45张格式文件（15图×PNG/SVG/PDF）、根目录Word和框架PPT、专业实践计划、插图源PPT和合集PDF。根目录保留工程入口、配置和日志。完整去向见[移动清单](handoff-moves.json)。图片按内容哈希查重未发现完全相同的多份文件，统一归库后未增加副本。

整理前所有科研文本、配置、CSV和Git初态保存在[历史快照](../../archive/2026-12-06-handoff/pre-import/inventory.json)，二进制移动采用原文件并按初始哈希核对。交接原文的本地版本仅修改资源链接。原始字节可在快照恢复。

[首页](../../motion-planning-home.md)及README重建，配置研究来源与草稿位置修正。原稿候选仍保留“博士论文思路_2.md”文件名；其对应此前思路的身份不因文件名推断而更改。V1.1主文、参考调研、HANDOFF和原索引均保留。没有改写Word正文。

## 研究内容整合

第二至第七章分别生成handoff-v1.1.md材料页，完整保留所摘源段的条件性推导和方法状态。第三章增加在线缩放和三阶约束；第四章汇集模态输出映射、保路径进度整形、增广联合优化与终端集合；第五章汇集供电/制动混杂模型、能量临界、动态电气可行域和可控集；第六章整合漂移、误差校准和策略分层；第七章组织耦合及消融。

[比较说明](../../01-thesis/revisions/handoff-comparison.md)与逐行diff用于回查。24项任务覆盖8项硬件/数据输入及16项推导、实现、验证与查新，含HANDOFF原18处TODO对照。实验验证矩阵放05-experiments/protocols。

## 文献与图件

176条候选分为D34/V47/E22/L73，规范化题名及可信DOI未发现可安全合并的重复。78条补入匹配元数据，88条题名与原DOI链接不符，另10条未获可靠匹配。所有条目待人工与全文核验。作者、日期、刊物及DOI的原始响应、失败原因、原线索均保留。[文献待核库](../../03-literature/pending/README.md)。

PNG、PDF、SVG可读取与渲染，15个PDF均含矢量绘图对象，图像联系表已人工查看。V1.0样图的数值与集合截面不能作为实机结果。图件未重新排版或导出，终稿字体、线型、尺寸和源PPT页码仍需逐图核准。

## 检查边界与后续输入

公式只检查Markdown数学定界符、非转义花括号、环境配对及关键表达的条件。尚未逐式证明或在最终Markdown/Word软件中逐页排版验收。检查记录及局部路径异常见[校验结果](handoff-validation.json)。

下一步先完成DYN-01、VIB-01/02、ELE-01/02：提供路径一至三阶导数、边界状态、周期预算、模态测量及整形接口，以及实际电源/制动拓扑、电容和支路同步采样。材料在本地保管。再实现固定权重标量整形与一条曲线路径对照，进而建立增广时间域优化。电气侧先核能量平衡和模式切换，再计算保守可控集参考解。P0文献及专利需逐篇核原文，不能据候选表宣称首次。

历史网页版资料快照未更新，包含新增内部材料的交接包不直接上传。原始研究笔记中的TODO、历史题名和未核引文均作为历史来源保留，不批量伪装为已解决。[[handoff-tasks]] · [[motion-planning-home]]
''')
with (R/'CHANGELOG.md').open('a',encoding='utf-8') as f:f.write('\n- 2026-12-06 V1.1-local-r1：按HANDOFF导入研究增量，重建首页，归档50个文件，统一15图，生成分章材料、24项任务和176条待核候选。保护整理前文本与Git初态，未改Word正文或提交。详情见 research/meeting_notes/handoff-import-report.md。\n')
print('Reference README, source index, report and changelog updated')
