"""Rebuild generated views from local evidence. Reading notes are created once."""

from literature_resources import *
import yaml, os
from collections import Counter
from urllib.parse import quote

day = "2026-12-07"
idx = R / "reference_index.csv"


def write(p, s, new=False):
    if new and p.exists():
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(s.rstrip() + "\n", encoding="utf8")
    tmp.replace(p)


def table(p, rs):
    import io

    b = io.StringIO(newline="")
    w = csv.DictWriter(
        b,
        fieldnames=list(dict.fromkeys(k for r in rs for k in r)),
        lineterminator="\n",
        quoting=csv.QUOTE_ALL,
    )
    w.writeheader()
    w.writerows(rs)
    write(p, "\ufeff" + b.getvalue())


def link(p, q, label):
    return (
        "["
        + label
        + "]("
        + quote(Path(os.path.relpath(q, p.parent)).as_posix(), safe="/")
        + ")"
    )


def front(t, kind="dashboard"):
    return f'---\ntitle: "{t}"\ncreated: {day}\nupdated: {day}\ntype: {kind}\ntags: [phd, literature]\nsources: [03-literature/reference_index.csv]\n---\n\n# {t}\n\n'


focus = {
    "D05": "先读 Hung 学位论文第 3 章（PDF 第 33 页起），再读预印本 II–IV、算法 1 和定理 2、3。固定路径及端点，逐次减半网格，记录时长、节点间最大越界和计算耗时。区分离散最优性与连续可行性。",
    "D07": "从 Hung 学位论文第 5 章（PDF 第 81 页起）转到预印本算法 1、III 的多重打靶和 IV 的奇异点。构造系数过零路径，与直接配点比较连接残差、失败比例和最坏耗时。另查力矩变化率约束能否写成同一形式。",
    "D10": "先看 DLR 演示，再读作者稿 III 的迭代生成、IV 的弧长插值和 V 的实验。对圆角折线路径分别做逐轴及标量降速，报告最大轮廓误差、加加速度和回溯耗时。",
    "V05": "取得正文后先确认平滑指标、时间目标及路径是否固定，再核对优化变量、约束和实验基线。固定端点扫描平滑参数，同时记录运动时间、峰值加加速度和残振。分开报告平滑与振动指标。",
    "V06": "从 2019 年前序研究入手，再核对目标论文的模态辨识、时变更新、延迟离散化与实验工况。留出独立构型，对比固定整形与时变整形，分别记录过程峰值、终端残振和附加延迟。",
    "V11": "先核对 SSRN 稿与期刊稿的作者、版本和符号，再提取重参数化函数、单调性及端点约束。固定 NURBS 曲线和插补周期，对比轮廓误差、残振与节拍。核对机床进给约束迁移至机器人时缺少哪些动力学项。",
    "E01": "先读 Richter 建模和轨迹讲义，再读预印本 II–III 的功率与优化目标，最后对照 IV–V。按同一符号约定积分驱动和回馈功率，核算储能变化与损耗。另做母线电压下限检查，区分节能目标和最短时间目标。",
    "E10": "先区分综述引用的原始研究与作者归纳，再核对恒功率近似、增量阻抗和源端稳定性条件。用带电容的简化母线扫描功率阶跃、源阻抗和初始电压，对照局部判据与瞬态最低电压。记录模型失效工况。",
    "L14": "先读作者博客与学位论文 Time-Varying LMPC for Time Optimal Problems（PDF 第 57 页起），再对照预印本定理 1–4 的原问题、松弛问题和假设。重复同一路径，逐轮记录可行率、步数、终端误差和求解时间。",
    "L15": "先看 L4DC 教程入口，再对照预印本算法 1、2 与定理 4.6 的假设。注入模型偏差，记录候选输入、修正量、约束裕量、回退次数和延迟。分开检验性能改善与约束保证。",
}


def clean(s):
    return html.unescape(re.sub("<[^>]*>", "", s)).strip()


def tex(s):
    return re.sub(r"([&%#$_])", r"\\\1", clean(s))


def bib(i, m):
    conf = m["type"] == "proceedings-article"
    typ = "inproceedings" if conf else "article"
    authors = " and ".join(
        tex(a["family"]) + (", " + tex(a["given"]) if a.get("given") else "")
        for a in m["author"]
    )
    fields = {
        "author": authors,
        "title": "{" + tex(first(m)) + "}",
        "booktitle" if conf else "journal": tex(m["container-title"][0]),
        "year": year(m),
        "volume": m.get("volume"),
        "number": m.get("issue"),
        "pages": m.get("page", "").replace("-", "--"),
        "doi": m["DOI"],
        "url": m.get("URL") if not m["DOI"] else "",
    }
    return (
        "@"
        + typ
        + "{MPTOMP"
        + i
        + ",\n"
        + ",\n".join("  " + k + " = {" + str(v) + "}" for k, v in fields.items() if v)
        + "\n}\n"
    )


def resources():
    out = []
    for p in sorted((O / "resource_checks").glob("*.json")):
        x = load(p)
        x.pop("outgoing", None)
        t = x["label"]
        u = x["url"]
        if (
            x.get("title") in ["Client Challenge", "- YouTube", ""]
            and x["status"] == "可访问"
            and not u.endswith(".mp4")
        ):
            x["status"] = "仅响应，内容待核"
        x["kind"] = (
            "代码"
            if "github.com/" in u
            else "视频"
            if "youtube.com" in u or u.endswith(".mp4")
            else "学位论文"
            if "学位" in t
            else "讲义"
            if "讲义" in t
            else "博客"
            if "博客" in t
            else "其他"
        )
        x["origin"] = (
            "第三方"
            if "patsnap" in u or x["id"] == "E10"
            else "作者或团队相关，归属见说明"
            if x["id"] != "V12"
            else "官方检索渠道"
        )
        x.update(load(P / "resource_annotations.json").get(u, {}))
        if x.get("local"):
            assert sha((R / x["local"]).read_bytes()) == x["sha256"]
        out.append(x)
    return out


def package_page(i, r, rr):
    d = package(i)
    p = d / "README.md"
    s = sections[i]
    n = 5 + 4 * list(names).index(i)
    src = (
        link(p, R / r["pdf_path"], "打开本地 PDF")
        if r["pdf_path"]
        else "待获取，见人工清单"
    )
    q = s.split("**学习问题：**")[-1].splitlines()[0]
    lines = [
        front(i + " " + names[i]),
        r["title"],
        r["author"] + " · " + r["venue"] + " · " + r["year"],
        f"[出版记录]({r['publisher_url']}) · {src} {r['pdf_version']} · {r['metadata_status']}",
        "## 精读与复现",
        r["section"] + "。" + q,
        focus[i],
        f"对照原汇报第 {n}–{n + 3} 页。将原文条件、个人推导、拟开展实验分别写入[阅读笔记](reading_note.md)。",
        "## 配套资料",
        "下列说明沿用计划或公开来源。访问状态只表示本轮检查范围。相关论文、课程和程序的适用范围需单独核对。",
    ]
    related = {
        "D05": ["D14", "D21"],
        "D07": ["D05", "D16"],
        "D10": ["D20", "D11"],
        "V05": ["V02", "V06"],
        "V06": ["V05", "V33"],
        "V11": ["V05", "V06"],
        "E01": ["E11", "E13"],
        "E10": ["E11", "E13"],
        "L14": ["L13", "L31"],
        "L15": ["L23", "L14"],
    }
    if i == "L15":
        lines.append(
            "学位论文目录已核。先读导论中预测安全过滤部分，再读 Part A 的 P3（印刷页 101 起），与独立论文对照。"
        )
    videos = []
    for a in rr:
        line = "- [" + a["label"] + "](" + a["url"] + ") · " + a["status"]
        if a.get("local"):
            line += " · " + link(p, R / a["local"], "本地文件")
        if a.get("commit"):
            line += " · " + a["commit"][:12] + " · " + (a.get("license") or "许可待核")
        lines.append(line)
        if a["kind"] == "视频":
            videos.append(
                line
                + "\n\n  "
                + " / ".join(
                    str(a.get(k) or "待核")
                    for k in ["title", "speaker", "duration", "date", "summary"]
                )
            )
    if videos:
        write(
            d / "videos/video_index.md",
            front(i + " 视频")
            + "依次列出标题、演讲者、时长、日期与内容。未观看或逐段核对。\n\n"
            + "\n\n".join(videos),
        )
        lines.append("[视频记录](videos/video_index.md)")
    lines += [
        "## 待核事项",
        "回查原文中问题定义、公式条件、实验数据出处与版本差异。未列出的作者笔记、讲义、学位论文章节、演讲、代码许可、补充数据和后续工作均待核。未执行外部代码。",
        link(p, O / "resource_index.csv", "资料状态与访问记录")
        + " · "
        + link(p, next(P.glob("*V1.0.md")), "原阅读计划及验收要求")
        + " · "
        + link(p, R / "README.md", "返回总索引"),
    ]
    lines.append("## 延伸阅读")
    for j in related[i]:
        a = load(C / (j + ".json"))
        dest = (
            R / a["path"]
            if a.get("path")
            else package(j) / "README.md"
            if j in names
            else O / "reading_index.md"
        )
        lines.append("- " + link(p, dest, j + " " + title(rows[j])))
    write(p, "\n\n".join(lines))
    write(
        d / "metadata.yaml",
        yaml.safe_dump(
            dict(record=r, resources=rr), allow_unicode=True, sort_keys=False
        ),
    )


def split_catalog(records):
    """Preserve manual additions outside the frozen V1.0 reading plan."""
    base, extra = [], []
    for record in records:
        (extra if record["id"].startswith("supplement-") else base).append(record)
    assert len(records) == len({r["ref_id"] for r in records})
    assert len(base) == 176 and {r["ref_id"] for r in base} == set(rows)
    counts = Counter(r["doi"].strip().lower() for r in records)
    for r in extra:
        assert r["doi"] and r["evidence"] and not r["bib_key"], r["id"]
        assert counts[r["doi"].strip().lower()] == 1
    return base, extra


def build():
    inputs()
    pdf_status = {r['path']:r['warning'] for r in read(O/'pdf_audit.csv')} if (O/'pdf_audit.csv').exists() else {}
    res = resources()
    table(O / "resource_index.csv", res)
    old, extra = split_catalog(read(idx))
    assert len(old) == 176 and {a["id"].split("-")[-1] for a in old} == set(rows)
    out = []
    missing = []
    refs = []
    seen = {}
    conflicts = []
    hashes = set()
    nav = []
    audit = []
    for r in old:
        i = r["id"].split("-")[-1]
        a = rows[i]
        q = a["阅读优先级"]
        x = load(C / (i + ".json"))
        m = x.get("record", {})
        o = x.get("openalex", {})
        rr = [z for z in res if z["id"] == i]
        r.setdefault("original_record", json.dumps(r, ensure_ascii=False))
        r.update(
            ref_id=i,
            priority=q,
            topic=dict(D="动力学", V="振动", E="机电耦合", L="学习控制")[i[0]],
            section=a["论文归属"],
            plan_title=a["题名（原始记录）"],
            plan_link=a["原调研链接（可能仅为引用链）"],
            week=a["计划周次"],
            deliverable=a["验收成果"],
            resources=" | ".join(z["url"] for z in rr),
            code=" | ".join(z["url"] for z in rr if z["kind"] == "代码"),
        )
        r.setdefault("reading_status", a["阅读状态"])
        r.setdefault("fulltext_review", "未登记")
        r.setdefault("cited", "未登记")
        if i == "V12":
            r.update(
                metadata_status="专利待官方核验",
                download_status="单列",
                note_path="patents/V12.md",
                doi="",
                verified="专利线索",
            )
            out.append(r)
            continue
        ok = bool(
            (x.get("manual") or x.get("score", 0) >= 0.975)
            and (m.get("DOI") or x.get("manual"))
            and author(m)
            and year(m)
        )
        if i == "L47":
            m["title"] = [
                "Real2Sim: Visco-elastic parameter estimation from dynamic motion"
            ]
        if i == "L19" and m.get("author"):
            m["author"][-1]["given"] = "Emmanuel J."
        au = m.get("author", [])
        oa = o.get("authorships", [])
        venue = " ".join(m.get("container-title", []))
        same = bool(
            ok
            and oa
            and score(first(m), o.get("title") or "") >= 0.97
            and len(oa) == len(au)
            and all(
                norm(b.get("family", ""))
                and norm(b["family"]) in norm(c["author"]["display_name"] or "")
                for b, c in zip(au, oa)
            )
        )
        formal = bool(
            ok
            and venue
            and m.get("type") in ["journal-article", "proceedings-article"]
            and (
                (
                    same
                    and str(o.get("publication_year"))
                    in (year(m), str(int(year(m)) - 1))
                )
                or i in names
            )
        )
        if i in ["L06", "L19", "L20", "L30", "L57", "D28", "E18", "L47"] and x.get(
            "path"
        ):
            formal = True
        if i in ["L56", "L50"]:
            formal = False
        if i == "V11":
            conflicts.append(
                "V11 的 OpenAlex 规范化首作者与 Crossref 不同，采用期刊 DOI 记录 Hexiong Li，SSRN 单列。"
            )
        if ok:
            doi = m.get("DOI", "").lower()
            if doi in seen:
                conflicts.append(
                    i + " 与 " + seen[doi] + " 同 DOI，保留原编号并暂停重复导出。"
                )
                formal = False
            elif doi:
                seen[doi] = i
            r.update(
                title=clean(first(m)),
                author="; ".join(
                    (
                        b.get("given", "") + " " + b.get("family", b.get("name", ""))
                    ).strip()
                    for b in au
                ),
                year=year(m),
                doi=doi,
                venue=clean(venue),
                publisher_url="https://doi.org/" + doi,
            )
        else:
            r.update(
                venue="",
                publisher_url="",
                doi="",
                author="",
                year="",
                title=a["题名（原始记录）"],
            )
        if formal:
            refs.append(bib(i, m))
        if ok and not doi:
            r["publisher_url"] = m["URL"]
        status = (
            "著录交叉核对"
            if formal
            else "会议记录，DOI 未确认"
            if ok and not doi
            else "Crossref 匹配，待复核"
            if ok
            else "待消歧"
            if x
            else "待检索"
        )
        path = x.get("path", "")
        assert not path or ok
        events = x.get("events", [])[x.get("start", 0) :]
        reason = (
            ""
            if path
            else "待检索"
            if not x
            else "著录需消歧"
            if not ok
            else "未取得可验证全文"
        )
        detail = " | ".join(
            dict.fromkeys(
                " ".join(v.split()) for u, v in events if u not in ("end", "Crossref")
            )
        )[:560]
        if path:
            b = (R / path).read_bytes()
            n, s = inspect(b)
            assert (
                sha(b) == x["sha256"]
                and len(b) == x["size"]
                and n == x["pages"]
                and (match(first(m), author(m), s) or approved_scan(i, b))
                and x["sha256"] not in hashes
            ), i
            hashes.add(x["sha256"])
        note = (
            package(i) / "reading_note.md"
            if i in names
            else R / "reading_notes" / (i + ".md")
            if q == "P1"
            else None
        )
        r.update(
            metadata_status=status,
            verified=status + "，引用前核原文",
            bib_key="MPTOMP" + i if formal else "",
            download_status="已获取" if path else reason,
            oa_url=x.get("source", "") if path else r.get("oa_url", ""),
            pdf_path=path,
            pdf_version=x.get("version", ""),
            source_type=x.get("local_origin") or url.urlsplit(x.get("source", "")).hostname or "",
            sha256=x.get("sha256", ""),
            bytes=x.get("size", ""),
            downloaded=x.get("downloaded", ""),
            failure=reason + ("。" + detail if detail and not path else ""),
            next_step="核版本、逐式精读并登记引用"
            if path
            else "核题名作者年份后，经学校馆藏或作者公开稿补齐",
            note_path=note.relative_to(R).as_posix() if note else "",
            evidence="download_reports/evidence/" + i + ".json" if x else "",
            package=package(i).relative_to(R).as_posix() + "/README.md"
            if i in names
            else "",
        )
        r["metadata_basis"] = x.get("manual") or (
            "Crossref + OpenAlex" if same else "Crossref 候选"
        )
        r["online_year"] = (
            str(m.get("published-online", {}).get("date-parts", [[None]])[0][0] or "")
            if ok
            else ""
        )
        r["access_checked"] = x.get("local_checked") or x.get("checked", "")
        r['file_status'] = ('可打开并逐页渲染，存在解析警告待复核' if pdf_status.get(path) else '可打开并逐页渲染' if path in pdf_status else '格式及首页检查通过，待逐页渲染') if path else '缺全文'
        if path:
            version = load(P / "version_checks.json").get(i, {})
            if version.get("sha256") == r["sha256"]:
                r["pdf_version"] = version["version"]
        if not path:
            missing.append(
                {
                    k: r[k]
                    for k in [
                        "ref_id",
                        "priority",
                        "title",
                        "author",
                        "year",
                        "doi",
                        "publisher_url",
                        "metadata_status",
                        "failure",
                        "next_step",
                        "evidence",
                    ]
                }
                | dict(
                    search="https://search.crossref.org/?q=" + quote(title(a)),
                    hint=a["阅读作用（原调研）"],
                )
            )
        if (
            not formal
            or x.get("manual")
            or "引用链" in a["原证据状态"]
            or (
                r["plan_link"].lower().find("10.") >= 0
                and r["doi"] not in r["plan_link"].lower()
            )
        ):
            audit.append(
                dict(
                    id=i,
                    target=title(a),
                    old_link=r["plan_link"],
                    candidate=first(m),
                    candidate_doi=m.get("DOI", ""),
                    status=status,
                    action="旧链接仅作线索，按目标核对",
                )
            )
        if note:
            write(
                note,
                front(i + " 阅读笔记", "summary")
                + r["title"]
                + "\n\n"
                + a["论文归属"]
                + " · "
                + a["阅读作用（原调研）"]
                + "\n\n"
                + a["验收成果"]
                + "\n\n"
                + link(note, idx, "按编号查当前版本和原文")
                + "\n\n## 原文证据\n\nTODO 版本、页码、公式、假设与边界。\n\n## 推导与复现\n\nTODO 输入、基线、指标、误差、代码版本和结果。\n\n## 论文迁移\n\nTODO 适用条件、反例、待核结论及实际引用位置。",
                True,
            )
        if i in names:
            package_page(i, r, rr)
        out.append(r)
    papers = sorted(
        [r for r in out if r["ref_id"] != "V12"],
        key=lambda r: (r["priority"], r["ref_id"]),
    )
    assert Counter(r["priority"] for r in papers) == dict(P0=10, P1=52, P2=113)
    split_catalog(out + extra)
    for r in extra:
        if not r["pdf_path"]:
            missing.append({k: r[k] for k in (
                "ref_id", "priority", "title", "author", "year", "doi",
                "publisher_url", "metadata_status", "failure", "next_step", "evidence"
            )} | dict(search=r["resources"], hint=r["notes"]))
    table(idx, out + extra)
    table(O / "missing_papers.csv", sorted(missing, key=lambda r: r["priority"]))
    table(O / "mapping_review.csv", audit)
    write(R / "references.bib", "\n".join(refs))
    report(papers, res, conflicts)


def report(ps, res, conflicts):
    stats = [
        "|优先级|候选|已存全文|缺全文|纳入 BibTeX|待检索|",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for q in ["P0", "P1", "P2", "合计"]:
        g = [r for r in ps if q == "合计" or r["priority"] == q]
        n = sum(bool(r["pdf_path"]) for r in g)
        stats.append(
            f"|{q}|{len(g)}|{n}|{len(g) - n}|{sum(bool(r['bib_key']) for r in g)}|{sum(not r['evidence'] for r in g)}|"
        )
    stats = "\n".join(stats)
    v = Counter(r["pdf_version"] for r in ps if r["pdf_path"])
    fail = Counter(r["download_status"] for r in ps if not r["pdf_path"])
    nav = []
    core = ["|专题|本地版本|资料入口|本地配套文件|", "|---|---|---:|---:|"]
    for r in ps:
        i = r["ref_id"]
        a = [x for x in res if x["id"] == i]
        if i in names:
            core.append(
                f"|[{i} {names[i]}]({r['package']})|{r['pdf_version'] or '缺全文'}|{len(a)}|{sum(bool(x.get('local')) for x in a)}|"
            )
        nav.append(
            "- "
            + r["priority"]
            + " "
            + i
            + " · "
            + r["title"]
            + " · "
            + r["section"]
            + " "
            + " ".join(
                "[" + label + "](../" + r[k] + ")"
                for k, label in [
                    ("package", "专题"),
                    ("note_path", "笔记"),
                    ("pdf_path", "原文"),
                ]
                if r[k]
            )
        )
    core = "\n".join(core)
    write(O / "reading_index.md", front("分级阅读索引") + "\n".join(nav))
    v = "，".join(
        f"{label} {v[key]} 篇"
        for key, label in [
            ("publishedVersion", "出版稿"),
            ("acceptedVersion", "接收稿"),
            ("submittedVersion", "投稿稿"),
            ("arXiv", "arXiv 稿"),
            ("版本待核", "版本待核"),
        ]
    )
    fail = "，".join(f"{k} {n} 篇" for k, n in fail.items())
    write(
        R / "patents/V12.md",
        front("V12 机器人轨迹整形专利线索", "source")
        + """原计划题名 Method and apparatus for shaping robot trajectories。第三方 [PatSnap](https://eureka.patsnap.com/patent/CN122683703A) 列出公开号 CN122683703A、申请号线索 202610785775.7、公开日线索 2026-09-04 和权利人字段 QKM TECH (DONG GUAN) CO LTD。该字段不能代替原始申请人著录。

**官方核验未完成。** 国家知识产权局检索入口及欧洲专利局查询未返回可核对的公开文本。访问错误见[资料索引](../download_reports/resource_index.csv)中 V12。请在[国家知识产权局](https://www.cnipa.gov.cn/)按公开号和申请号交叉检索，保存公布说明书和权利要求书。逐项登记申请人中文全称、公开日期、独立权利要求原文及从属关系，再与第四章的进度整形、时变参数和轨迹重建逐项比对。摘要不能确定保护范围。未纳入论文统计或 BibTeX。""",
    )
    write(
        O / "slides_revision.md",
        front("精读汇报待修订页")
        + """原 52 页汇报保留。以下页码按文件页序，补齐正文后逐式比对并注明版本、公式位置和适用条件。

|编号|页码|核对内容|
|---|---|---|
|V05|17–20、49|核平滑定义、时间目标、整形延迟与比较基线。第 18 页教学式单列。|
|V06|21–24、49|核模态估计、时变更新、分数延迟和残振测量。第 22 页候选模型单列。|
|V11|25–28、49|逐项比对 SSRN 和期刊稿的重参数化、边界约束及对象。第 26 页补原式出处。|
|E10|33–36、50|区分综述与被引原始模型，核负增量阻抗成立范围、稳定判据和瞬态限制。第 34 页标明推导来源。|

第 46、47 页保留教学算例标识。D05 第 5–8 页对照定理条件，D07 第 9–12 页查奇异点，D10 第 13–16 页查回溯条件，E01 第 29–32 页查能量符号，L14 第 37–40 页查松弛假设，L15 第 41–44 页查回退前提。""",
    )
    write(
        R / "README.md",
        front("博士论文文献库")
        + """按第三至六章组织。保留原长编号，阅读时使用 ref_id。V12 单列为[专利线索](patents/V12.md)。

[主索引](reference_index.csv) · [正式著录](references.bib) · [阅读入口](download_reports/reading_index.md) · [下载报告](download_reports/download_report_V1.0.md) · [人工清单](download_reports/missing_papers.csv) · [核验报告](download_reports/verification_report.md) · [汇报修订页](download_reports/slides_revision.md)

"""
        + "下表仅统计原阅读计划，主索引中 supplement- 开头的增量记录另计。\n\n"
        + stats
        + "\n\n## 核心精读\n\n"
        + core
        + """

## 维护

路径相对于本目录，旧 source_file 仍相对于项目根目录。original_record 保存原字段快照，notes 保留历史判断。以 metadata_status、download_status、reading_status、fulltext_review、cited 分别记录著录、获取、阅读、逐式核验、引用。空值表示未知。正式引用前应复核原文与学校格式。

从工程根目录执行以下命令。抓取逐条写入 evidence，生成目录时同步 CSV、BibTeX 和报告。可用 --ids D05 D07 指定编号，去掉 --dry-run 实际下载。已校验文件自动跳过。失败记录保留访问历史，新增公开入口写入 reading_plan/fulltext_overrides.json。先备份手工修改，生成页会重建，个人阅读笔记仅首次创建。

~~~powershell
.thesis-venv/Scripts/python.exe scripts/analysis/literature_fetch.py --priority P0 --dry-run
.thesis-venv/Scripts/python.exe scripts/analysis/literature_fetch.py --priority P1 --failed
.thesis-venv/Scripts/python.exe scripts/analysis/literature_resources.py
.thesis-venv/Scripts/python.exe scripts/analysis/literature_catalog.py
.thesis-venv/Scripts/python.exe scripts/validation/validate_literature.py
~~~

代码归档脚本 literature_code.py 单独运行，仅查询公开提交并保存 ZIP。未经许可核验请勿分发。论文、学习资料和原始汇报由本地独立备份。""",
    )
    files = list(dict.fromkeys(x["local"] for x in res if x.get("local")))
    lines = ["- [" + Path(f).name + "](../" + quote(f) + ")" for f in files]
    issues = [
        "D03 的 KU Leuven 早稿题名不同，未作为目标全文。V09、L42、L70 按期刊版本区分同题会议稿。L30 采用 PMLR 书目页码，下载稿为篇内页码。",
        "D03 旧链接指向 V05，已按目标题名重查。",
        "V05 和 L14 的在线年为 2020，卷期年为 2021。主表按卷期年，原年份保留在快照。",
    ] + conflicts
    write(
        O / "download_report_V1.0.md",
        front("下载报告 V1.0")
        + stats
        + "\n\n版本按机构库标注或来源分类。"
        + v
        + "。publishedVersion 为来源标注出版稿，acceptedVersion 为接收稿，submittedVersion 为投稿稿，arXiv 按平台稿单列。未逐篇比对出版版。\n\n缺失分组 "
        + fail
        + "。网络错误、验证页、未定位开放副本和首页匹配失败分列于[人工清单](missing_papers.csv)与逐项 evidence。无法访问不等于付费。\n\n## 专题覆盖\n\n"
        + core.replace("](study_packages/", "](../study_packages/")
        + "\n\n入口包含待核线索。作者博客、讲义、学位论文、视频、代码提交和许可见[资源索引](resource_index.csv)。未运行第三方代码。已保存或复用的配套文件如下。\n\n"
        + "\n".join(lines)
        + "\n\n## 著录差异与后续阅读\n\n"
        + "\n".join("- " + s for s in issues)
        + "\n\n[映射复核清单](mapping_review.csv)保留旧链接和候选记录。[专利](../patents/V12.md)不计入分母。先用 D05 建立同路径基线，再用 D07、D10 检查三阶约束和轮廓误差。同步通过馆藏补 V05、V06、V11、E10，按[页码](slides_revision.md)修订。随后对照 E01、L14、L15 的能量、迭代可行性和回退假设。",
    )


if __name__ == "__main__":
    build()
