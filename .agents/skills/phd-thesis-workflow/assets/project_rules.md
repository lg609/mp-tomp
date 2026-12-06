# MP-TOMP 北航协作机器人博士论文

本目录的科研图、答辩、论文、实验、文献、导入、研究进度和版本维护默认使用 $phd-thesis-workflow。若未列入会话技能，直接读取 .agents/skills/phd-thesis-workflow/SKILL.md 并按需加载模块。命令在本目录执行，优先 .thesis-venv/Scripts/python.exe。

- 运行配置见 config。学校规范原件唯一位置为 90-sources/规范/论文撰写要求.pdf。先核适用版本。题名、主稿候选及待决项见配置和技能 references/decisions.md。未指定不改论文、不搬原件。
- 01-thesis 管正文，03-literature 管文献，04-methods 管方法，05-experiments 管实验，90-sources 管来源。正式图索引为 figures/figure_index.csv。示例仅放隔离目录。保持原始数据只读，结论可追溯，缺项写 TODO。
- 本目录已有独立 Git 仓库。先核仓库根目录及 Git 状态，不覆盖用户修改，不自动提交或推送。内部资料未经授权不得外传。重要更新记 CHANGELOG.md。知识页沿用上级 SCHEMA.md，同步日期、index.md 和 log.md。

- 统一题名《协作机器人多物理约束时间最优运动规划方法研究》。研究保留原思路框架，来源见 config/thesis_config.yaml，当前 V1.1 增量在 01-thesis/论文思路/博士论文思路.md，七章正文加独立结论。科研图遵循北航规范，无学院补充要求。网页包由技能 scripts/build_web.py 从审核后的模块生成，更新见 references/sync.md。

- 研究项目简称 MP-TOMP，英文全称 Multi-Physics Time-Optimal Motion Planning。正式中文论文题名不变。目录按需创建，不预建空章节、实验或研究方向。章节材料直接放01-thesis/chapters；任务清单为01-thesis/research-tasks.md；已有汇报归01-thesis/presentations；历史维护记录归archive。

- 用户已确认现行论文为01-thesis/drafts/博士学位论文_多物理约束时间最优运动规划_V0.2.docx，框架汇报为01-thesis/presentations/博士论文研究框架与核心思路_V0.2.pptx。以用户生成的版本为准；Codex此前生成的MP-TOMP同版本稿和V0.1归档于archive/previous-versions。
