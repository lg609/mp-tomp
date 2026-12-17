"""Cross-check PDFs with MuPDF warnings using Poppler without changing originals."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from literature_catalog import *
import subprocess


def main():
    output = []
    previews = R.parent / ".workflow-tests/literature-poppler"
    previews.mkdir(parents=True, exist_ok=True)
    for r in read(O / "pdf_audit.csv"):
        if not r["warning"]:
            continue
        p = R / r["path"]
        prefix = previews / p.stem
        result = subprocess.run(
            ["pdftoppm", "-r", "10", "-png", str(p), str(prefix)],
            capture_output=True,
            timeout=120,
        )
        files = list(previews.glob(p.stem + "-*.png"))
        output.append(
            dict(
                path=r["path"],
                pages=r["pages"],
                rendered=len(files),
                exit=result.returncode,
                diagnostic=result.stderr.decode("utf8", "replace")[:1800],
                status="逐页渲染完成"
                if result.returncode == 0 and len(files) == int(r["pages"])
                else "需人工处理",
            )
        )
    table(O / "poppler_audit.csv", output)
    assert all(r["status"] == "逐页渲染完成" for r in output)
    print("Poppler", len(output), "PDFs", sum(int(r["pages"]) for r in output), "pages")


if __name__ == "__main__":
    main()
