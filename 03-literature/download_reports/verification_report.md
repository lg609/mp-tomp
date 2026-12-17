---
title: "完整性核验"
created: 2026-12-07
updated: 2026-12-07
type: dashboard
tags: [phd, literature]
sources: [03-literature/reference_index.csv]
---

# 完整性核验

本轮离线检查通过下列断言。核验时间 2026-12-07T02:58:41+00:00。

- 阅读计划 Markdown 分组、CSV 和旧索引共 176 个唯一编号，优先级保持 10、52、113，V12 单列。待检索 0 项。
- 输入哈希及逐页文字见 [input_audit.json](input_audit.json)。PPTX 原件与归档副本哈希一致，52 页，提取 65 个外链关系（含重复），备注栏仅见页码。
- 主论文 PDF 共 64 份，SHA-256 无重复。连同学习资料共打开 71 个 PDF，逐页低分辨率渲染 1913 页。首尾摘录与解析警告见 [PDF 检查表](pdf_audit.csv)。可打开和首页匹配不能证明每页内容完整，未逐页人工审校。
- 缺失 111 项，与主表差集一致。核对本地 Markdown 链接 324 处、10 份专题 YAML、3 个代码 ZIP 的 CRC、文件大小和散列。未执行外部代码。
- BibTeX 共 165 条，键、DOI 或官方入口去重及括号检查通过，未运行排版。无 DOI 的已核会议或期刊文献保留来源 URL。其他条目按 Crossref 题名、作者、出版信息核对，通常再核 OpenAlex 题名、作者序列及年份，P0 另与阅读计划核对。卷期年优先。数据库匹配仍需正式引用前复查。
- 访问记录仅反映检查当时结果。视频未观看，资料归属、版本差异及原文推导仍需人工复核。专利未获官方权利要求。未修改主稿或原汇报。

## 渲染提示

- D13_2024_lee_OnThePerformanceOfJerkConstrained_032eada7.pdf · syntax error: could not parse color space (130 0 R) Ignoring Page blending colorspace. premature end of data in flate filter ... repeated 2 times... syntax error: could not parse c
- D14_2018_pham_TimeOptimalPathTrackingViaReachability_56d6d33b.pdf · syntax error: could not parse color space (130 0 R) Ignoring Page blending colorspace.
- L02_2022_brunke_SafeLearningInRoboticsFromLearning_28264ab0.pdf · syntax error: could not parse color space (225 0 R) Ignoring Page blending colorspace. freetype could not find any cmaps ... repeated 2 times... syntax error: could not parse color
- L06_2019_lutter_DeepLagrangianNetworksUsingPhysicsAs_03ddf815.pdf · bogus font (KBYHGI+rtxmi) ascent/descent values (0 / -207) bogus font (AOUSEX+rtxmi7) ascent/descent values (0 / -207)
- L08_2017_lorenzen_AdaptiveModelPredictiveControlWithRobust_72d0f9a1.pdf · closepath with no current point ... repeated 11 times...
- L19_2021_gibbs_AdaptiveConformalInferenceUnderDistributionShift_09bafbdf.pdf · repaired broken tree structure in outline
- L47_2019_hahn_Real2sim_e13dfef6.pdf · bogus font (AFXWEF+LinLibertineI) ascent/descent values (0 / -235) bogus font (DSXESD+rtxmi) ascent/descent values (0 / -207) bogus font (AFXWEF+LinLibertineI) ascent/descent value
- TIME-OPTIMAL MOTION PLANNING AND CONTROL-thesis-Hung.pdf · bogus font (IEFOPM+AdvOT0de51fd2) ascent/descent values (0 / -201)
