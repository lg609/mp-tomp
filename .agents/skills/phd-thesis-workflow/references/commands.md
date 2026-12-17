# 使用手册

打开论文目录的新会话，直接描述任务，或写 `$phd-thesis-workflow 将指定 PPT 页面导出为论文插图，并检查图内字号`。已启动的会话若未重新发现技能，按 AGENTS.md 读取入口。命令均从论文目录执行。不要同时写同一 CSV。

## 环境与初始化

本机已创建 .thesis-venv。迁移后用 Python 3.10+ 重建。PowerShell 示例中前三行定义路径，安装命令只在缺依赖时执行。

```powershell
$s = (Resolve-Path .agents/skills/phd-thesis-workflow/scripts).Path
$py = "$PWD\.thesis-venv\Scripts\python.exe"
$env:PYTHONUTF8 = '1'
# python -m venv .thesis-venv
# & $py -m pip install -r "$s/requirements.txt"
& $py "$s/init_thesis_project.py" .
# 按需安装统计库
# & $py -m pip install scipy pandas
```

PPTX 优先桌面 PowerPoint 与 pywin32，需可用的交互用户会话和 COM 注册。否则安装 LibreOffice Impress，把 soffice 加入 PATH 并用 --backend libreoffice，或在可信软件中导出 PDF 后登记页码。字体不足从授权来源安装宋体、Times New Roman、微软雅黑，或在配置中指定并记录替换，定稿核准。Poppler、Inkscape、Graphviz 均非必需。命令不会安装 Office 或自动上传。

## 插图

先制作可编辑源。图号与逻辑键独立。可直接编辑 UTF-8 CSV，或执行以下示例（替换为实际文件、图题、证据与页码）。

```powershell
& $py "$s/update_figure_index.py" fig_ch03_region 'source_file=figures/source/pptx/model.pptx' source_slide=3 'title_cn=动态可行域' 'chapter=3' 'figure_type=流程图' 'evidence_type=理论示意' 'crop=0,0.12,1,0.95'
& $py "$s/export_figures.py" --ids fig_ch03_region --width 15 --dpi 600 --svg path
& $py "$s/validate_figures.py" fig_ch03_region
```

每行一个 ID，同一文件可多行，页码从 1 起，--ids 后可空格列多个，--all 处理全表。默认跳隐藏页，--include-hidden 显式纳入。crop 是相对于原页左上角的左、上、右、下比例，留空为全页。随后按近白背景裁边加边距，彩底或需保持精确字号时用 --no-trim 并手工指定边界。裁剪不是安全删除。复杂元素、动画取态、跨页重排先在副本处理。PPT 内部链接、字体、特效和母版须人工核对。

曲线先由脚本输出最终尺寸的单页 PDF，索引同时填 script_path、data_source 和参数，建议 --no-trim。使用 config/thesis.mplstyle，参照 demo.py 检测字体、应用配色，记录替换。不同物理量分图，标注证据类别。照片保留原图和标度，PDF/SVG 容器不改变像素质量。--svg text 尽量保留可编辑文字，源字体编码及已有轮廓会限制效果。默认 path 保留源文件。EMF/EPS/TIFF 按投稿需求另行转换。

各格式按版本独立目录存放，文件主体相同。成功后自动更新索引并保存旧行、裁剪、尺寸、检测结果至 figures/logs/export.jsonl。失败返回非零，检查日志，未入索引的部分输出不得交付。隐藏跳过保留原行。日志字号仅统计 PDF 可提取文字，需实际看 previews、独立打开 SVG 及 PDF 并核查最终插入比例。--svg 和尺寸会写回索引。通过人工检查后用更新脚本填写 status、notes。重要输出写变更记录。

## 实验和测试

```powershell
& $py "$s/register_experiment.py" ELE --date 2026-12-06 --purpose '核对母线电压时间轴' --raw 'D:\实际路径\记录.csv'
& $py "$s/demo.py" .workflow-tests/sample2
Push-Location .workflow-tests/sample2
& $py "$s/export_figures.py" --all --no-trim
& $py "$s/validate_figures.py" fig_demo_flow fig_demo_curve
Pop-Location
```

实验登记按日期分配未占用编号、复制并校验哈希、生成 YAML 和索引。原始区按只读约定管理，不修改系统 ACL。补全元数据并按 experiments.md 处理。失败时检查残留目录，不覆盖重试。演示目录须为新路径。示例为理论流程与解析函数算例，隐藏空页应跳过，不得引用为研究结果。

## 数据检查和回归

```powershell
& $py "$s/audit_samples.py" '记录.csv' --time time_ms --unit ms
& $py "$s/test_workflow.py"
```

检查脚本只读 CSV，报告缺失、时间重复、倒序、正间隔分布和原始哈希。单位由操作者指定，仍须核对物理测点、真实刷新频率与时间同步。统计或滤波按课题编写独立脚本。验收范围见 verification.md。


## 按需建目录

当前工程为 MP-TOMP。不预建空目录。图导出时建立对应格式和日志目录，实验登记时建立该次数据目录。章节材料直接放01-thesis/chapters，任务清单放01-thesis/research-tasks.md，已有汇报放01-thesis/presentations。

## 文献管理与按编号精读

输入“精读D05”“精读V06”或“精读L15并做可编辑PPT”。入口自动路由到 paper-reading.md，完整规则见 literature.md，统一报告模板在 assets/paper-reading-template.md。

~~~powershell
.thesis-venv/Scripts/python.exe .agents/skills/phd-thesis-workflow/scripts/prepare_reading.py --help
.thesis-venv/Scripts/python.exe .agents/skills/phd-thesis-workflow/scripts/prepare_reading.py D05
.thesis-venv/Scripts/python.exe .agents/skills/phd-thesis-workflow/scripts/prepare_reading.py V06 --output .workflow-tests/reading-v06/context.json
~~~

默认命令仅输出资料清单。--output 写一个新的逐页文本上下文，不覆盖已有文件，不生成完成状态或阅读结论。代理须继续读取原文页面与模板，再撰写详细中文报告。扫描件、缺全文或哈希异常会返回相应状态，按模块处理。现有学习PPT只是配套资料，缺正文时不能据此宣布全文精读。

下载和资料刷新复用工程 scripts/analysis/literature_fetch.py、literature_resources.py、literature_code.py、literature_catalog.py。执行参数和范围见 literature.md，避免为单篇任务全库重抓。工程优先使用 .thesis-venv，定位提取需 PyMuPDF，目录生成还需 PyYAML。Poppler 第二次渲染为按需复查。
