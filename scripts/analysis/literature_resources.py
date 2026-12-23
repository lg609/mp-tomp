"""Extract local reading sources and check public study links. No external code is run."""

from literature_fetch import *
import zipfile, xml.etree.ElementTree as ET, shutil

plan = next(P.glob("*V1.0.md")).read_text(encoding="utf-8-sig")
sections = {s[:3]: s for s in plan.split("## 4.")[0].split("\n### ")[1:]}
names = dict(
    zip(
        "D05 D07 D10 V05 V06 V11 E01 E10 L14 L15".split(),
        "TOPPRA ThirdOrderTOPP PathAccurateOTG TimeOptimalSmooth TimeVaryingShaping PathReparameterization RegenerativeDrive ConstantPowerLoad MinimumTimeLMPC PredictiveSafetyFilter".split(),
    )
)


def package(i):
    return R / "study_packages" / (i + "-" + names[i])


def inputs():
    f = next(P.glob("*V1.0.pptx"))
    a = R.parent / "01-thesis/presentations/literature" / f.name
    a.parent.mkdir(parents=True, exist_ok=True)
    if not a.exists():
        shutil.copy2(f, a)
    assert sha(a.read_bytes()) == sha(f.read_bytes())
    with zipfile.ZipFile(f) as z:
        assert not z.testzip()

        def extract(k):
            s = "ppt/" + k + ".xml"
            rel = s.rsplit("/", 1)[0] + "/_rels/" + s.split("/")[-1] + ".rels"
            if s not in z.namelist():
                return "", []
            return "\n".join(
                e.text or ""
                for e in ET.fromstring(z.read(s)).iter()
                if e.tag.endswith("}t")
            ), [
                e.get("Target")
                for e in ET.fromstring(z.read(rel))
                if e.get("TargetMode") == "External"
            ] if rel in z.namelist() else []

        slides = []
        for n in range(1, 53):
            t, h = extract("slides/slide" + str(n))
            b, l = extract("notesSlides/notesSlide" + str(n))
            slides.append(
                dict(
                    page=n,
                    text=t,
                    notes=b,
                    links=h + l,
                    urls=re.findall(r"https?://[^\s，。；）]+", t + "\n" + b),
                )
            )
    assert len(rows) == 176 and set(names) == set(sections) == {
        i for i, r in rows.items() if r["阅读优先级"] == "P0"
    }
    for line in plan.split("## 4.")[1].splitlines():
        if re.match(r"^\| [DVEL] \|", line):
            for j, col in enumerate(line.split("|")[2:5]):
                assert set(re.findall("[DVEL][0-9]{2}", col)) == {
                    i
                    for i, r in rows.items()
                    if i.startswith(line[2]) and r["阅读优先级"] == "P" + str(j)
                }
    save(
        O / "input_audit.json",
        dict(
            files={p.name: sha(p.read_bytes()) for p in P.glob("*V1.0.*")},
            slides=slides,
        ),
    )


extra = """E01|团队轨迹优化讲义|https://academic.csuohio.edu/richter-hanz/wp-content/uploads/sites/61/2023/02/Trajectory.pdf
E01|团队建模讲义|https://academic.csuohio.edu/richter-hanz/wp-content/uploads/sites/61/2023/02/Modeling1.pdf
E01|作者项目页列出的程序|https://github.com/csurowing/regenrobotics
E01|团队演示一|https://www.youtube.com/watch?v=z7B2AlWAXis
E01|团队演示二|https://www.youtube.com/watch?v=DmRABfKjJDg
E01|团队演示三|https://www.youtube.com/watch?v=-wqAdJ92OIY
V06|2019 前序会议论文 PDF|https://www.scitepress.org/Papers/2019/78345/78345.pdf
V12|欧洲专利局 OPS 著录查询|https://ops.epo.org/3.2/rest-services/published-data/publication/epodoc/CN122683703/biblio
V12|欧洲专利局 OPS 权利要求查询|https://ops.epo.org/3.2/rest-services/published-data/publication/epodoc/CN122683703/claims
D05|作者学位论文，第三章|https://personal.ntu.edu.sg/cuong/docs/thesis-Hung.pdf
D05|作者主页|https://hungpham2511.github.io/
D14|同一作者学位论文，第六章|https://personal.ntu.edu.sg/cuong/docs/thesis-Hung.pdf
D20|Ruckig 实现|https://github.com/pantor/ruckig
L06|DeLaN 实现线索|https://github.com/milutter/deep_lagrangian_networks
L13|基础 LMPC 预印本|https://arxiv.org/abs/1609.01387
L13|作者 LMPC 示例|https://github.com/urosolia/LMPC
L14|作者 LMPC 示例，核对适用算法|https://github.com/urosolia/LMPC
L14|作者学位论文|https://urosolia.github.io/downloads/LMPC_Thesis.pdf
L14|前序工作 L13|https://arxiv.org/abs/1609.01387
L15|作者主页|https://www.kimpeter.de/
L15|ETH 报告资料，核对内容|https://ethz.ch/content/dam/ethz/special-interest/mavt/dynamic-systems-n-control/idsc-dam/Research_Frazzoli/TuesdayTalks/wabersich.pdf
V12|国家知识产权局公布公告查询|https://epub.cnipa.gov.cn/
V12|国家知识产权局检索系统|https://pss-system.cponline.cnipa.gov.cn/
V12|欧洲专利局公开文本查询|https://worldwide.espacenet.com/publicationDetails/biblio?CC=CN&NR=122683703A&KC=A
V12|第三方线索|https://eureka.patsnap.com/patent/CN122683703A"""


def links():
    for i, s in sections.items():
        for t, u in re.findall(r"\[([^\]]+)\]\((https?[^)]+)\)", s):
            yield i, t, u
    for line in extra.splitlines():
        yield line.split("|")


def check(item):
    i, t, u = item
    p = O / "resource_checks" / (i + "-" + sha(u.encode())[:12] + ".json")
    if load(p).get("status") == "可访问":
        return
    x = dict(
        id=i,
        label=t,
        url=u,
        checked=stamp(),
        status="待核",
        title="",
        local="",
        sha256="",
        license="",
        commit="",
        version="",
        speaker="",
        duration="",
        date="",
        summary="",
        detail="",
    )
    try:
        if u.endswith("thesis-Hung.pdf"):
            f = next((R / "papers").glob("*thesis-Hung.pdf"), None)
            if f is None:
                f = next(R.glob("*thesis-Hung.pdf"))
            x.update(
                local=f.relative_to(R).as_posix(),
                sha256=sha(f.read_bytes()),
                title=pdf.open(f)[0].get_text()[:160],
                status="本地已有，远程待核",
            )
            save(p, x)
            return
        if "github.com/" in u:
            api = u.replace("github.com/", "api.github.com/repos/")
            m = json.loads(get(api)[0])
            x.update(
                title=m["full_name"],
                license=(m.get("license") or {}).get("spdx_id", ""),
                summary=m.get("description"),
                version=m["default_branch"],
            )
            x["commit"] = json.loads(get(api + "/commits/" + m["default_branch"])[0])[
                "sha"
            ]
        elif u.endswith(".mp4"):
            with http.urlopen(http.Request(u, method="HEAD"), timeout=15) as f:
                x["detail"] = f.headers.get("Content-Type", "")
        else:
            b, f = get(u)
            if b"%PDF-" in b[:1000]:
                n, s = inspect(b)
                x["title"] = " ".join(s[:210].split())
                if i in names:
                    dest = (
                        package(i)
                        / ("thesis" if "学位" in t else "supplementary")
                        / (
                            i
                            + "_"
                            + Path(url.urlsplit(u).path).stem
                            + "_"
                            + sha(b)[:8]
                            + ".pdf"
                        )
                    )
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if not dest.exists():
                        dest.write_bytes(b)
                    x.update(local=dest.relative_to(R).as_posix(), sha256=sha(b))
            else:
                s = b.decode("utf8", "ignore")
                m = re.search(r"<title[^>]*>(.*?)</title>", s, re.I | re.S)
                x["title"] = html.unescape(" ".join(m[1].split())) if m else ""
                x["detail"] = f.split("?")[0]
                x["outgoing"] = list(
                    dict.fromkeys(
                        url.urljoin(f, html.unescape(v))
                        for v in re.findall(r'href=["\']([^"\']+)', s, re.I)
                        if re.search(
                            r"pdf|github.com/|youtube|\.zip|\.mp4|download|bitstream",
                            v,
                            re.I,
                        )
                    )
                )[:80]
                if re.search(
                    "client challenge|just a moment|access denied|captcha|robot check|request rejected|404 |forbidden",
                    x["title"],
                    re.I,
                ):
                    raise ValueError(x["title"])
                if "youtube.com/watch" in u:
                    for k, v in [
                        ("speaker", "author"),
                        ("date", "publishDate"),
                        ("duration", "lengthSeconds"),
                        ("summary", "shortDescription"),
                    ]:
                        m = re.search('"' + v + '":"([^"]+)"', s)
                        if m:
                            x["channel" if k == "speaker" else k] = m[1][:160]
        x["status"] = "可访问"
    except Exception as e:
        x["detail"] = str(e)[:220]
    save(p, x)


if __name__ == "__main__":
    inputs()
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(check, links()))
