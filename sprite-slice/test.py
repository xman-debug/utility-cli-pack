from PIL import Image
tool = "./sprite-slice"
import json
import subprocess
import tempfile
from pathlib import Path


def run(code, *args):
    p = subprocess.run([tool, *args, "--json"], capture_output=True)
    assert p.returncode == code, p
    assert not p.stderr
    data = json.loads(p.stdout)
    if code:
        assert "error" in data and b"private" not in p.stdout
    return data


with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    src = out / "private.png"
    run(2)
    for flag in ("--help", "--version"):
        subprocess.run([tool, flag], check=True, stdout=subprocess.DEVNULL)

    im = Image.new("RGBA", (12, 8))
    im.paste("red", (1, 1, 4, 3))
    im.paste("blue", (8, 2, 11, 3))
    im.paste("green", (3, 6, 5, 8))
    im.save(src)
    before = src.read_bytes()
    args = [src, "-o", out, "--grid", "2", "2"]
    result = run(0, *args)
    target = out / "frame-0001.png"
    assert Image.open(target).size == (6, 4)
    assert result == json.loads((out / "atlas.json").read_text())
    trimmed = run(0, *args, "--trim", "--force")["frames"]
    assert len(trimmed) == 4 and trimmed[0]["x"] == 1
    assert Image.open(target).size == (3, 2)
    auto = run(0, src, "-o", out, "--auto", "--force")["frames"]
    assert [(f["x"], f["y"]) for f in auto] == [(1,1),(8,1),(3,6)]
    run(1, src, "-o", out, "--grid", "5", "1")
    run(1, *args)
    run(0, *args, "--force")
    assert src.read_bytes() == before
    run(1, out / "private-missing", *args[1:])
    run(1, target, "-o", out, "--grid", "1", "1", "--force")
    print("OK")
