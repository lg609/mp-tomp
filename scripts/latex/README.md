# 本地 LaTeX 编译与页面预览

在论文工程根目录运行。源文件、参考文献和图片保留原位置，生成文件写入源文件旁的 `build` 目录。

```powershell
# 将路径换成实际 LaTeX 工程入口；示例检查 PDF 第 3—5 页。
& ./scripts/latex/build.ps1 -Source ./实际工程/main.tex -FirstPage 3 -LastPage 5

# 隔离环境验收示例，不属于论文正文或正式模板。
& ./scripts/latex/build.ps1 -Source ./.workflow-tests/texlive-20261208/main.tex

# 只生成 PDF。
& ./scripts/latex/build.ps1 -Source ./实际工程/main.tex -NoPreview
```

依赖 TeX Live 的 `latexmk`、XeLaTeX 及模板要求的宏包；PNG 预览另需 PATH 中可用的 `pdftoppm`。当前桌面运行环境附带 Poppler。默认生成 150 dpi 预览，使用 `-Dpi 300` 可提高分辨率。

脚本在 PATH 尚未刷新时会尝试本机的 `D:/texlive/2026/bin/windows`，只调整本次脚本进程的 PATH。换机应安装 TeX Live 并配置 PATH。

保存后连续编译可以在 LaTeX 工程目录运行：

```powershell
latexmk -xelatex -pvc -view=none -outdir=build main.tex
```

按 `Ctrl+C` 停止监听。PNG 预览由构建脚本按需生成，不随上述监听命令自动更新。

正式论文模板须按 `90-sources/规范/论文撰写要求.pdf` 核对；本次安装及验收不迁移 Word 主稿，也不认定任何第三方模板已经符合北航规范。
