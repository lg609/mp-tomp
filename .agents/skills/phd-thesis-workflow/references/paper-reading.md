# 按编号精读论文

触发示例包括“精读D05”“精读 V06”“精读 handoff-v1.1-D05”“精读L15并做可编辑PPT”。使用本技能，不另建精读技能。用户只要求精读时以详细中文报告为主，需要汇报、公式演示或算法流程讲解时按请求与实际用途制作 PPT。核心证据规则见 [integrity.md](integrity.md)，全文管理见 [literature.md](literature.md)。

## 定位与证据入口

将原长编号映射到保留的短 ref_id，按 reference_index.csv 精确定位，不做题名模糊替代。可运行技能 scripts/prepare_reading.py，默认输出只读资料清单，--output 写入一个新的 JSON，包含按 PDF 页序分段的全文文字、哈希、配套资料和已有报告路径。先看 --help。工具不生成精读结论，也不改阅读状态。

~~~powershell
.thesis-venv/Scripts/python.exe .agents/skills/phd-thesis-workflow/scripts/prepare_reading.py D05
.thesis-venv/Scripts/python.exe .agents/skills/phd-thesis-workflow/scripts/prepare_reading.py V06 --output .workflow-tests/reading-v06/context.json
~~~

先核 current record 中的 pdf_path、sha256、pdf_version、file_status、note_path、package 与 evidence，再读专题 README、metadata.yaml、resource_index.csv 和现有笔记／汇报。03-literature/论文精读/manifest.json 中已有十份 PPT 的说明也属于阅读范围证据。已有汇报中教学推导、候选模型或摘要导读仍需回查原文。

全文存在且哈希一致时逐段读正文和相关附录，并查看包含关键公式、图表、算法、证明及实验的实际页面。提取文字仅是定位辅助，不能代替公式和版面核对。扫描件需要 OCR 或页面视读。哈希不符、加密、解析失败或多条同编号时先核文件身份，不对不明版本作确定结论。未入索引 PDF 列为候选，核题名作者和版本后再登记。

全文缺失时先查本地未登记候选和已有作者资料，再按 literature.md 用现有下载工具尝试该编号的合法全文。任务需要写索引时保护手工修改再运行目录生成工具。失败后仍可交付有明确证据范围的资料导读和待核表，不把导读标成全文精读。2026-12-07 的 V05、V06、V11、E10 缺正文仅是历史状态，每次重查本地，不能永久阻断后续请求。

## 报告生成

读取 [统一模板](../assets/paper-reading-template.md)，用实际证据填充全部相关部分。模板是章节和检查提示，不能将占位稿当作成品。中文报告应展开核心推导的中间步骤、证明条件、算法实现和实验依据，篇幅随问题复杂度调整，不以固定字数代替深度。十二项包括背景、科学问题、假设、模型、公式推导、算法、证明、实验、局限性、博士论文关系、创新性对照及复现计划。不适用项说明依据，缺证据项保留 TODO。

把关键判断写入证据表，使用本地文件及版本、PDF 页序／印刷页码、原节和公式／定理编号。报告的自推导采用独立编号，说明推导前提和单位。原文不证明的结论不得补写成作者定理，摘要不能支撑逐式核验。时间最优性必须说明离散或连续、局部或全局，以及适用条件。与第三至六章的对应以当前配置和已确定框架为准，研究建议作为拟研究增量，不修改正文或总体框架。

默认复用已有专题或 reading_notes。有专题时放在对应专题内，例如 D05_精读报告_V1.0.md，并由该专题已有 reading_note.md 添加链接。其他编号放 reading_notes。已有同名报告保留，修订另存版本，不覆盖用户笔记。新知识页按上级 SCHEMA.md 写日期、来源、索引和日志。只在实际完成后更新 reading_status，全文核验与引用状态另行记录，不因报告或 PPT 存在就标已读。

## 可编辑 PPT

需要 PPT 时按现有 presentations 工具工作流，并读 figures.md、beihang.md、export.md 与 quality.md。复用既有 03-literature/论文精读 路径及命名习惯，修订另存，普通框架汇报沿用 01-thesis/presentations。报告为内容来源，PPT 逐页标明对应来源位置、版本和证据类型。

内容按问题与假设、模型与推导、算法与理论、实验与局限、博士关系及复现组织，密集推导拆页。标题、正文、公式、流程和曲线尽量采用可编辑文本、原生公式及矢量图元。数学文本不等于 Office Equation，对实际形式如实说明。引用原图注明出处和改绘情况，整页截图不能满足可编辑要求。自绘示意和教学算例明确标注，不能当作原论文实验。

PPT 投影字号按 figures.md 的汇报建议，论文插图另按最终宽度五号及学校规范核验。若另导出论文图，登记 figure_index.csv 并复用现有导出脚本。交付前实际渲染全部页，查看公式、图注、中文、裁切、遮挡和字体，抽查图元可编辑性、文件可打开及外链。未在 PowerPoint 实机验证要注明，不能从 ZIP 可打开推断全部版面正确。

## 质量与状态

按 quality.md 逐项记录通过、未通过、未检查或不适用。交付报告、来源清单、覆盖范围、待核项和实际执行的测试。自动提取、哈希一致与渲染通过均不能代替学术精读。细读、复现与创新查新各自报告完成范围，复现无执行记录时保持计划状态。
