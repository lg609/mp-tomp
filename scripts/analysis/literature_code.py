"""Read public Git refs and archive selected study code as inert ZIP files."""

from literature_resources import *
import subprocess, io


def snapshot(item):
    i, t, u = item
    p = O / "resource_checks" / (i + "-" + sha(u.encode())[:12] + ".json")
    x = load(p) or dict(id=i, label=t, url=u, checked=stamp())
    try:
        ref = subprocess.check_output(
            [
                "git",
                "-c",
                "credential.interactive=never",
                "ls-remote",
                "--symref",
                u + ".git",
                "HEAD",
            ],
            timeout=45,
            text=True,
        )
        rev = re.search(r"([a-f0-9]{40})\s+HEAD", ref)[1]
        branch = ref.split()[1].split("/")[-1]
        x.update(
            commit=rev,
            version=branch,
            status="远端提交已核",
            detail="git ls-remote HEAD",
            checked=stamp(),
        )
        if i in names:
            b, _ = get(
                "https://codeload.github.com/"
                + u.split("github.com/")[1]
                + "/zip/"
                + rev,
                65000000,
            )
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert not z.testzip()
                for f in z.namelist():
                    if len(f.split("/")) == 2 and Path(f).name.lower().startswith(
                        ("license", "copying")
                    ):
                        s = z.read(f).decode("utf8", "replace")
                        x["license"] = (
                            "MIT"
                            if "MIT License" in s[:300]
                            else " / ".join(s.strip().splitlines()[:2])[:130]
                        )
            dest = (
                package(i)
                / "code"
                / (i + "_" + u.split("/")[-1] + "_" + rev[:10] + ".zip")
            )
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                dest.write_bytes(b)
            x.update(local=dest.relative_to(R).as_posix(), sha256=sha(b))
    except Exception as e:
        x["detail"] = str(e)[:210]
    save(p, x)


if __name__ == "__main__":
    for item in links():
        if "github.com/" in item[2]:
            snapshot(item)
