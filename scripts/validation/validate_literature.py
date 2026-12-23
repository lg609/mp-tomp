"""Offline integrity audit. Run after literature_catalog.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from literature_catalog import *


def verify():
    rs = read(idx)
    ps = [r for r in rs if r["ref_id"] != "V12"]
    missing = read(O / "missing_papers.csv")
    base, extra = split_catalog(rs)
    assert len(ps) == 175 + len(extra)
    assert {r["ref_id"] for r in missing} == {
        r["ref_id"] for r in ps if not r["pdf_path"]
    }
    bs = (R / "references.bib").read_text(encoding="utf8")
    assert bs.count("{") == bs.count("}")
    keys = re.findall(r"^@\w+\{([^,]+),", bs, re.M)
    assert len(keys) == len(set(keys)) and set(keys) == {
        r["bib_key"] for r in ps if r["bib_key"]
    }
    assert len(set(r["doi"] or r["publisher_url"] for r in ps if r["bib_key"])) == len(
        keys
    )
    fs = set()
    dig = set()
    pending = []
    for r in rs:
        i = r["ref_id"]
        if i in rows:
            assert r["priority"] == rows[i]["阅读优先级"]
        else:
            assert r["priority"] in ("P0", "P1", "P2")
        for k in ["note_path", "package", "pdf_path", "evidence"]:
            if r.get(k):
                assert (R / r[k]).is_file(), (i, k)
        if i == "V12":
            continue
        if not r["evidence"]:
            pending.append(i)
        if r["bib_key"]:
            assert (r["doi"] or r["publisher_url"]).lower() in bs.lower()
        if r["pdf_path"]:
            p = R / r["pdf_path"]
            b = p.read_bytes()
            assert (
                sha(b) == r["sha256"]
                and len(b) == int(r["bytes"])
                and sha(b) not in dig
            )
            dig.add(sha(b))
            fs.add(p)
            if not p.name.startswith(i + "_"):
                # A supplied file keeps the original name. Require full title match.
                name = p.stem.replace("_", " ").casefold().removesuffix(" pdf")
                assert name == r["title"].casefold(), i
        if i in names:
            m = yaml.safe_load(
                (package(i) / "metadata.yaml").read_text(encoding="utf8")
            )
            assert {k: str(v) for k, v in m["record"].items()} == r, (i, "yaml")
    zips = 0
    for r in read(O / "resource_index.csv"):
        assert r["id"] in rows
        if r["local"]:
            p = R / r["local"]
            assert sha(p.read_bytes()) == r["sha256"]
            if p.suffix == ".pdf":
                fs.add(p)
            if p.suffix == ".zip":
                with zipfile.ZipFile(p) as z:
                    assert not z.testzip()
                zips += 1
    # Author theses listed as supplementary resources can also live in papers/.
    listed = {p for p in fs if (R / "papers") in p.parents}
    assert set((R / "papers").rglob("*.pdf")) == listed
    for p in list(O.rglob("*.json")) + list(P.glob("*.json")):
        load(p)
    warnings = []
    pages = 0
    summary = []
    pdf.TOOLS.mupdf_display_errors(False)
    pdf.TOOLS.mupdf_warnings()
    for p in sorted(fs):
        with pdf.open(p) as d:
            assert len(d) >= 2 and not d.needs_pass
            for page in d:
                pix = page.get_pixmap(matrix=pdf.Matrix(0.25, 0.25))
                assert pix.width and pix.height
                pages += 1
            w = pdf.TOOLS.mupdf_warnings()
            if w:
                warnings.append("- " + p.name + " · " + " ".join(w.split())[:180])
            summary.append(
                dict(
                    path=p.relative_to(R).as_posix(),
                    pages=len(d),
                    first_page=" ".join(d[0].get_text().split())[:220],
                    last_page=" ".join(d[-1].get_text().split())[-130:],
                    warning=w[:200],
                )
            )
    summary = [
        {
            k: v.replace("\x00", "\ufffd") if isinstance(v, str) else v
            for k, v in r.items()
        }
        for r in summary
    ]
    table(O / "pdf_audit.csv", summary)
    slides = load(O / "input_audit.json")["slides"]
    assert len(slides) == 52 and all(s["text"] for s in slides)
    report = O / "verification_report.md"
    links_checked = 0
    for p in [
        R / "README.md",
        *O.glob("*.md"),
        *(R / "study_packages").rglob("*.md"),
        *(R / "reading_notes").glob("*.md"),
        R / "patents/V12.md",
    ]:
        if p == report:
            continue
        for u in re.findall(r"\]\(([^)]+)\)", p.read_text(encoding="utf8")):
            if "://" not in u:
                target = (p.parent / url.unquote(u)).resolve()
                assert target.exists() or target == report, (p, u)
                links_checked += 1
    write(
        report,
        front("完整性核验")
        + f"""本轮离线检查通过下列断言。核验时间 {stamp()}。

- 原阅读计划 176 个唯一编号，优先级保持 10、52、113，V12 单列。另有 {len(extra)} 条增量记录。待检索 {len(pending)} 项。
- 输入哈希及逐页文字见 [input_audit.json](input_audit.json)。PPTX 原件与归档副本哈希一致，52 页，提取 {sum(len(s["links"]) for s in slides)} 个外链关系（含重复），备注栏仅见页码。
- 主论文 PDF 共 {len(dig)} 份，SHA-256 无重复。连同学习资料共打开 {len(fs)} 个 PDF，逐页低分辨率渲染 {pages} 页。首尾摘录与解析警告见 [PDF 检查表](pdf_audit.csv)。可打开和首页匹配不能证明每页内容完整，未逐页人工审校。
- 缺失 {len(missing)} 项，与主表差集一致。核对本地 Markdown 链接 {links_checked} 处、10 份专题 YAML、{zips} 个代码 ZIP 的 CRC、文件大小和散列。未执行外部代码。
- BibTeX 共 {len(keys)} 条，键、DOI 或官方入口去重及括号检查通过，未运行排版。无 DOI 的已核会议或期刊文献保留来源 URL。其他条目按 Crossref 题名、作者、出版信息核对，通常再核 OpenAlex 题名、作者序列及年份，P0 另与阅读计划核对。卷期年优先。数据库匹配仍需正式引用前复查。
- 访问记录仅反映检查当时结果。视频未观看，资料归属、版本差异及原文推导仍需人工复核。专利未获官方权利要求。未修改主稿或原汇报。

## 渲染提示

"""
        + ("\n".join(warnings) or "未记录解析警告。"),
    )
    print(
        len(dig),
        len(missing),
        len(keys),
        pages,
        "warnings",
        len(warnings),
        "pending",
        len(pending),
    )


if __name__ == "__main__":
    verify()
