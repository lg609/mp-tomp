# 本机验收记录 · 2026-12-06

Codex 桌面 26.1123.13983.0，CLI 0.174.0，Python 3.10 项目虚拟环境。用系统 skill-creator 初始化和校验。技能为项目级。未在新会话实测自动发现。上级和本级 AGENTS.md 提供入口。

隔离测试在工程 .workflow-tests/verified，环境清单 environment.txt，样例登记见该处 figures/figure_index.csv。comparison.png 每行依次为 SVG、PDF、PNG 的实际渲染。首轮混排出现中文缺字，已分段指定宋体和 Times New Roman 后重做。只采用 verified 的结果。

- Windows PowerPoint 实际打开示例副本，按索引导出第 1 页，裁掉标题，跳过隐藏第 2 页。流程图 3544 × 851。曲线取解析函数的假设算例，3544 × 1654。均为 15 cm、600 dpi。三格式已逐图渲染对照。两个 PDF 分别检测到 7 和 62 个绘制对象，SVG 路径模式分别检测到 55 和 173 个 path 元素。计数不等于科学审查。
- 正式索引留空。未推断既有 PPT 每页的论文用途、主稿或真实实验结论。没有迁移、编辑或提交既有正文、汇报和数据。
- 未实测 LibreOffice、复杂动画、跨机字体替换和投稿专用格式。自动校验不能判定全部乱码、科学逻辑、真实分辨率、图题是否适当或是否可公开。脚本只处理指定页和裁剪框。复杂重排、图内字体修订、引用核准和定稿需逐项执行。
- 可重跑 scripts/test_workflow.py 做离线回归，完整 Office 示例见 commands.md。
