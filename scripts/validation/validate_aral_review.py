"""只读核验本地审查证据和稿件。数学例子不运行 ARAL。"""
from pathlib import Path
import csv, hashlib, json, re, zipfile
from lxml import etree as ET
import yaml

root = Path(__file__).resolve().parents[2]
def read(p):
    return (root / p).read_text(encoding="utf-8-sig")
def digest(p):
    return hashlib.sha256((root / p).read_bytes()).hexdigest()
def rows(p):
    return list(csv.DictReader(read(p).splitlines()))
def check():
    evidence = json.loads(read("90-sources/aral-plan-code-evidence.json"))
    for r in evidence["artifacts"]:
        assert digest(r["path"]) == r["sha256"], r["id"]
        assert 1 <= r["start_line"] <= r["end_line"] <= len(read(r["path"]).splitlines())
    cfg = yaml.safe_load(read("config/thesis_config.yaml"))
    master, review = cfg["confirmed_master"], cfg["code_review_revision"]
    assert digest(master) == "ba65595cebb0e52256b1a928455ce07d5a06db713f31d4b048a81c13a2ce3fa5"
    with zipfile.ZipFile(root / master) as a, zipfile.ZipFile(root / review) as b:
        assert b.testzip() is None and set(a.namelist()) == set(b.namelist())
        changed = {n for n in a.namelist() if a.read(n) != b.read(n)}
        assert changed == {"word/document.xml","word/header12.xml","word/settings.xml","word/styles.xml"}
        old, new = (ET.fromstring(z.read("word/document.xml")) for z in (a,b))
        def elements(tree, path):
            return [ET.tostring(e, method="c14n", exclusive=True) for e in tree.xpath(path,namespaces=tree.nsmap)]
        for path in ("//m:oMath", "//w:drawing", "//w:tbl", "//w:bookmarkStart", "//w:instrText"):
            assert elements(old,path) == elements(new,path), path
        assert evidence["head"][:8] in "".join(new.itertext())
        style = ET.fromstring(b.read("word/styles.xml"))
        ids = style.xpath("//w:style/@w:styleId",namespaces=style.nsmap)
        assert len(ids) == len(set(ids))
    tasks = rows("01-thesis/research-tasks.csv")
    text = read("01-thesis/research-tasks.md")
    assert len({r["task_id"] for r in tasks}) == len(tasks)
    for r in tasks:
        assert "|" + "|".join(list(r.values())[:7]) + "|" in text, r["task_id"]
    indexed = {r["source_file"]:r for r in rows("90-sources/material_index.csv")}
    for p in (master,review,cfg["code_review_source"],"90-sources/aral-plan-code-evidence.json",
              "01-thesis/research-tasks.csv","01-thesis/research-tasks.md","motion-planning-home.md"):
        assert indexed[p]["sha256"] == digest(p), p
    # 两段常加速度和局部时间拉伸反例，数值为假设量。
    b = [0.,1.,0.]
    acc = [(y-x)/2 for x,y in zip(b,b[1:])]
    power = [(10-9/k**2)/k for k in (1,2)]
    assert acc == [.5,-.5] and power == [1.,3.875]
    return dict(source_ranges=len(evidence["artifacts"]), master_sha256=digest(master),
                review_sha256=digest(review), tasks=len(tasks), math=len(elements(new,"//m:oMath")),
                drawings=len(elements(new,"//w:drawing")), synthetic_acc=acc, synthetic_power_W=power,
                aral_runtime_test=False)
if __name__ == "__main__":
    print(json.dumps(check(),indent=2))
