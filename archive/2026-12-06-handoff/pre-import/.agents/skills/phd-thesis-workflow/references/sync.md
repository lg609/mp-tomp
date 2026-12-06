# 本地维护与发布

只维护本地 references 模块、工程 config 和经审核的研究摘要。web_instructions、web_skill、web_setup 只描述网页端交互。共享学术规则直接从本地模块生成。research.md 的目录占位符由脚本从《思路1.md》第六部分提取。只有经审查的标题及概述可发布。研究原文变化后重新核对摘要、目录和拟创新，校规变化后先复核 beihang.md 及配置。配置变更同步初始化模板。禁止直接修改 chatgpt_web 作为长期来源。

从论文根目录执行。先核独立 Git 根目录和工作区，保留历史发行版本。更新 references/release.yaml 的版本、日期和变更。《思路1.md》变化时，脚本打印按 UTF-8、统一换行计算的来源摘要。核对研究内容后更新 reviewed_research_sha256，再预览。该来源摘要只留本地。若出现不属于工具的文件或手工修改，先另存并核对，不能直接覆盖。

```powershell
$py = '.\.thesis-venv\Scripts\python.exe'
$b = '.\.agents\skills\phd-thesis-workflow\scripts\build_web.py'
& $py $b --preview
# 阅读 .workflow-tests/web-review/ 下的全部候选文本，核对来源、目录、版本和敏感信息。
# 将下一行参数换为预览打印的完整内容摘要，仅在完成核查后执行。
& $py $b --publish '审核过的SHA256'
& $py $b --check
```

预览只生成白名单文本。发布重新计算内容摘要，校验上次生成物，拒绝未经审核的内容、同版不同内容及外来文件。压缩包不携带目录外文件、系统路径、原文件时间戳或 Git 记录。敏感模式检测只作辅助，人工逐项复核商业秘密、产品信息、身份和授权范围。导出不会提交、推送或上传。手动替换网页来源和项目指令，见生成的 SETUP.md。
