from PIL import Image
tool = "./palette-css"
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

    im = Image.new("RGBA", (10, 1))
    im.paste("red", (0,0,4,1))
    im.paste("white", (4,0,6,1))
    im.paste("black", (6,0,7,1))
    im.save(src)
    before = src.read_bytes()
    args = [src, "-o", out]
    colors = run(0, *args)["colors"]
    assert len(colors) == 3
    assert [(c["white"], c["black"]) for c in colors] == [(4,5.25),(1,21),(21,1)]
    assert colors[0]["lightness"] == 50
    target = out / "palette.css"
    assert "--color-1: #FF0000" in target.read_text()
    assert "5.25:1" in (out / "palette.html").read_text()
    run(2, *args, "-n", "0")
    Image.new("RGBA", (1,1)).save(out / "empty.png")
    run(1, out / "empty.png", "-o", out, "--force")
    run(1, *args)
    run(0, *args, "--force")
    assert src.read_bytes() == before
    run(1, out / "private-missing", *args[1:])
    run(1, target, *args[1:], "--force")
    print("OK")
