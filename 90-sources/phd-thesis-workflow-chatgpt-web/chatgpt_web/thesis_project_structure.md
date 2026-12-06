# 工程映射

本地沿用已有编号目录，AGENTS.md 和 config/thesis_config.yaml 由本地读取。01-thesis 放章节、草稿、修订、输出；根目录已有 Word 与 PPT 原位保留，确定主稿后登记路径，新修订另存版本。03-literature/reference_index.csv 登记引文，90-sources/material_index.csv 登记其他导入物，学校规范和附件统一在 90-sources/规范，记录来源、日期、适用批次和哈希。04-methods 管模型代码。05-experiments 管实验。figures 管源图和版本化导出，presentations 管新汇报，research 管计划、问题、推导和进度，publications 按实际投稿建立，archive 存历史。章节目录按实际结构建立。scripts 放课题代码，技能脚本不重复复制。

工程初始化是增量操作，不覆盖既有配置。已存在的同名文件需检查字段兼容。重要变更写日期、依据、输入输出、版本和未决项。空目录不会随 Git 自动迁移，可重跑初始化。二进制按体量选择 Git、LFS 或独立受控存储，忽略派生物不能替代保密审查。先查 git status，再限定修改范围。不要自动暂存、提交、推送、重置或删除。

## 当前结构与索引

研究按《思路1.md》组织。config 管运行配置，.agents/skills/phd-thesis-workflow 管技能，chatgpt_web 为生成快照。工程已有独立 Git 仓库，先核仓库根目录。所有目录都是本地相对位置。网页仅建议归档位置和索引行，不得声称访问过本地文件。

figures/figure_index.csv 按稳定的 fig_chNN_英文短名 关联题名、章节、类型、证据、源文件、页码、数据和脚本、导出路径、推荐宽度、审核状态、版本、日期及备注。调章后保留逻辑键。实际题注由正文自动连续编号。05-experiments/experiment_index.csv 关联实验与元数据。README.md 为工程入口，CHANGELOG.md 记录重要改动。每份正式材料只设一个权威源。
