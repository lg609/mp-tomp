"""Public literature retrieval. Run literature_catalog.py to publish the saved checkpoints."""

import argparse, csv, json, re, time, hashlib, threading, html, unicodedata, difflib, urllib.request as http, urllib.parse as url
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import pymupdf as pdf

R = Path(__file__).resolve().parents[2] / "03-literature"
P = R / "reading_plan"
O = R / "download_reports"
C = O / "evidence"


def read(p):
    return list(csv.DictReader(p.open(encoding="utf-8-sig")))


rows = {r["稳定ID"]: r for r in read(next(P.glob("*V1.0.csv")))}


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def save(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_suffix(".tmp")
    t.write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf8")
    t.replace(p)


def load(p):
    return json.loads(p.read_text(encoding="utf8")) if p.exists() else {}


def norm(t):
    return re.sub(
        "[^a-z0-9]",
        "",
        unicodedata.normalize("NFKD", html.unescape(re.sub("<[^>]*>", "", t))).lower(),
    )


def title(r):
    return r["题名（原始记录）"].split("（")[0].split(" — ")[-1].strip()


def sha(b):
    return hashlib.sha256(b).hexdigest()


locks = defaultdict(threading.Lock)
last = defaultdict(float)
timeout = 15


def get(u, limit=42000000):
    if not u.startswith(("http://", "https://")):
        raise ValueError("invalid URL")
    h = url.urlsplit(u).hostname
    for n in range(2):
        try:
            with locks[h]:
                time.sleep(max(0, last[h] + 1.2 - time.monotonic()))
                last[h] = time.monotonic()
            req = http.Request(
                u,
                headers={
                    "User-Agent": "MP-TOMP-Library/1.0 (academic literature research)"
                },
            )
            with http.urlopen(req, timeout=timeout) as f:
                b = f.read(limit + 1)
                if len(b) > limit:
                    raise ValueError("size limit")
                return b, f.url
        except Exception as e:
            if any(
                k in str(e)
                for k in ["CERTIFICATE_VERIFY_FAILED", "IncompleteRead", "[Errno 2]"]
            ):
                import subprocess

                b = subprocess.check_output(
                    [
                        "curl.exe",
                        "-fsSL",
                        "--proto",
                        "=https",
                        "--max-time",
                        str(timeout * 2),
                        "--max-filesize",
                        str(limit),
                        "-w",
                        "\n%{url_effective}",
                        u,
                    ]
                )
                b, f = b.rsplit(b"\n", 1)
                return b, f.decode()
            if n or getattr(e, "code", 500) < 500:
                raise
            time.sleep(3)


def first(m):
    return " ".join(m.get("title", []))


def author(m):
    return (m.get("author") or [{}])[0].get("family", "")


def score(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def year(m):
    for k in ["published-print", "published", "issued", "published-online"]:
        v = m.get(k, {}).get("date-parts", [[None]])[0][0]
        if v:
            return str(v)
    return ""


def inspect(b):
    if b"%PDF-" not in b[:1000] or b"%%EOF" not in b[-8192:]:
        raise ValueError("非完整 PDF")
    with pdf.open(stream=b, filetype="pdf") as d:
        if len(d) < 2 or d.needs_pass:
            raise ValueError("单页或加密，待人工核对")
        return len(d), "\n".join(d[i].get_text() for i in range(min(2, len(d))))


def match(t, a, s):
    z = norm(s[:8500])
    k = norm(t)
    return bool(
        k
        and a
        and norm(a) in z
        and (
            k in z
            or (
                len(k) > 42
                and difflib.SequenceMatcher(None, k, z, autojunk=False)
                .find_longest_match()
                .size
                >= len(k) * 0.91
            )
        )
    )


def approved_scan(i, b):
    return load(P / "scan_checks.json").get(i, {}).get("sha256") == sha(b)


def fetch(i):
    r = rows[i]
    p = C / (i + ".json")
    x = load(p)
    t = title(r)
    if (
        x.get("path")
        and (R / x["path"]).exists()
        and sha((R / x["path"]).read_bytes()) == x["sha256"]
    ):
        return
    for k in ["path", "sha256", "size", "pages", "downloaded", "version", "url"]:
        x.pop(k, None)
    x.update(id=i, checked=stamp())
    events = x.setdefault("events", [])
    x["start"] = len(events)

    def event(u, s):
        events.append([u, str(s)[:300]])
        save(p, x)

    def data(u):
        try:
            if "api.crossref.org" in u:
                with locks["crossref-serial"]:
                    return json.loads(get(u)[0])
            return json.loads(get(u)[0])
        except Exception as e:
            event(u, e)
            return {}

    m = x.get("record") or load(R / "pending/metadata_cache" / (i + ".json")).get(
        "record", {}
    )
    override = load(P / "reviewed_records.json").get(i)
    if override:
        x.pop("openalex", None)
        m = override.get("record") or data(
            "https://api.crossref.org/works/" + override["doi"]
        ).get("message", {})
        if not m:
            raise ValueError("reviewed record unavailable " + i)
        x.update(manual=override["basis"])
    if score(t, first(m)) < 0.975 and not x.get("manual"):
        u = (
            "https://api.crossref.org/works?query.title="
            + url.quote_plus(t)
            + "&rows=5"
        )
        ms = data(u).get("message", {}).get("items", [])
        m = max([m] + ms, key=lambda a: score(t, first(a)))
        x["search"] = u
    x["record"] = {
        k: m[k]
        for k in [
            "title",
            "author",
            "DOI",
            "published-print",
            "published-online",
            "published",
            "issued",
            "container-title",
            "volume",
            "issue",
            "page",
            "article-number",
            "type",
            "publisher",
            "URL",
            "link",
        ]
        if k in m
    }
    x["score"] = score(t, first(m))
    doi = m.get("DOI", "")
    if not (x.get("manual") or (x["score"] >= 0.975 and doi and author(m) and year(m))):
        event("Crossref", "题名或著录不确定，停止自动映射")
        return
    loc = []
    pages = []
    ar = []

    def add(u, v="版本待核"):
        if (
            u
            and u.startswith(("https://", "http://"))
            and not re.search(
                r"sci-hub|researchgate\.net|academia\.edu|libgen", u, re.I
            )
        ):
            loc.append((u, v))

    oa = data("https://api.openalex.org/works/https://doi.org/" + doi) if doi else {}
    if doi and (oa.get("doi") or "").lower().endswith("/" + doi.lower()):
        x["openalex"] = {
            k: oa.get(k)
            for k in [
                "id",
                "title",
                "publication_year",
                "authorships",
                "primary_location",
            ]
        }
        for l in oa.get("locations", []):
            if l.get("is_oa"):
                add(l.get("pdf_url"), l.get("version") or "版本待核")
                if l.get("landing_page_url"):
                    pages.append(l["landing_page_url"])
    for u in [
        r["本轮已核原文入口"],
        r["原调研链接（可能仅为引用链）"] if "引用链" not in r["原证据状态"] else "",
    ] + pages:
        a = re.search(r"arxiv.org/(?:abs|pdf)/([\w./-]+)", u or "")
        if a:
            ar.append("https://arxiv.org/pdf/" + a[1])
        elif u and ("elib.dlr.de" in u or u.endswith(".pdf")):
            pages.append(u) if u not in pages else None
    for u in ar:
        add(u)
    for u in load(R / "reading_plan/fulltext_overrides.json").get(i, []):
        add(u)
    seen = set()

    def tryone(u, v):
        if re.search(r"\.(mp4|mov|avi)(\?|$)", u, re.I):
            return False
        if u in seen:
            return False
        seen.add(u)
        try:
            b, f = get(u)
            if b"%PDF-" not in b[:1000]:
                s = b.decode("utf8", "ignore")
                for tag in re.findall(r"<meta\b[^>]+>", s, re.I):
                    if "citation_pdf_url" in tag.lower():
                        a = re.search(r'content=["\']([^"\']+)', tag, re.I)
                        if a:
                            add(url.urljoin(f, html.unescape(a[1])))
                event(u, "HTML 或非 PDF，检查公开全文入口")
                return False
            n, s = inspect(b)
            if not match(first(m), author(m), s) and not approved_scan(i, b):
                event(u, "首页题名或作者未自动匹配 " + s[:115])
                return False
            if "arxiv.org" in f:
                v = "arXiv"
            d = dict(
                D="D-dynamics", V="V-vibration", E="E-electromechanical", L="L-learning"
            )[i[0]]
            name = (
                "_".join(
                    [
                        i,
                        year(m),
                        norm(author(m)),
                        "".join(
                            w.capitalize()
                            for w in re.findall("[a-zA-Z0-9]+", first(m))[:6]
                        ),
                        sha(b)[:8],
                    ]
                )
                + ".pdf"
            )
            dest = R / "papers" / d / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                dest.write_bytes(b)
            if sha(dest.read_bytes()) != sha(b):
                raise ValueError("本地哈希冲突")
            x.update(
                path=dest.relative_to(R).as_posix(),
                sha256=sha(b),
                size=len(b),
                pages=n,
                downloaded=stamp(),
                version=v,
                url=f.split("?")[0] if "X-Amz-" in f else f,
                source=u,
            )
            event(u, "OK")
            return True
        except Exception as e:
            event(u, e)
            return False

    x["oa_candidates"] = list(loc)
    save(p, x)
    for u, v in sorted(loc, key=lambda l: l[1] != "publishedVersion"):
        if tryone(u, v):
            return
    for u in list(dict.fromkeys(pages + (["https://doi.org/" + doi] if doi else [])))[
        :5
    ]:
        if tryone(u, "版本待核"):
            return
        for a, v in loc:
            if tryone(a, v):
                return
    ss = (
        data(
            "https://api.semanticscholar.org/graph/v1/paper/DOI:"
            + doi
            + "?fields=title,openAccessPdf"
        )
        if doi
        else {}
    )
    add((ss.get("openAccessPdf") or {}).get("url"))
    for a, v in loc:
        if tryone(a, v):
            return
    event("end", "未取得可核对的公开全文")


def main():
    global timeout
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--priority", choices=["P0", "P1", "P2"])
    a.add_argument("--ids", nargs="+", choices=list(rows))
    a.add_argument("--dry-run", action="store_true")
    a.add_argument("--failed", action="store_true")
    a.add_argument("--timeout", type=int, default=15)
    a.add_argument("--workers", type=int, choices=range(1, 7), default=5)
    o = a.parse_args()
    timeout = o.timeout

    def run(i):
        print(i, flush=True)
        if not o.dry_run:
            try:
                fetch(i)
            except Exception as e:
                print(i, repr(e), flush=True)
                p = C / (i + ".json")
                x = load(p)
                x.update(id=i, checked=stamp())
                x.setdefault("events", []).append(["worker", repr(e)[:300]])
                save(p, x)

    for q in ["P0", "P1", "P2"]:
        ids = [
            i
            for i, r in rows.items()
            if r["阅读优先级"] == q
            and (not o.priority or q == o.priority)
            and (not o.ids or i in o.ids)
            and (not o.failed or not load(C / (i + ".json")).get("path"))
        ]
        with ThreadPoolExecutor(o.workers) as pool:
            list(pool.map(run, ids))


if __name__ == "__main__":
    main()
