import struct
tool = "./glb-summary"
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
        assert ("error" in data or data.get("warnings")) and b"private" not in p.stdout
    return data


with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    src = out / "private.glb"
    run(2)
    for flag in ("--help", "--version"):
        subprocess.run([tool, flag], check=True, stdout=subprocess.DEVNULL)

    def save():
        raw = json.dumps(doc).encode()
        raw += b" " * (-len(raw)%4)
        src.write_bytes(struct.pack("<4sIII4s", b"glTF", 2, len(raw)+20,
                                    len(raw), b"JSON") + raw)

    doc = dict(asset=dict(version="2.0"),
               meshes=[dict(primitives=[dict(attributes=dict(POSITION=0), indices=1)])],
               accessors=[dict(count=4,min=[0,0,0],max=[1,2,3]),dict(count=6),
                          dict(count=2,min=[1],max=[3.5])],
               nodes=[dict(scale=[2,3,1],children=[1]),dict(mesh=0)],
               images=[dict(bufferView=0),dict(uri="private.jpg")],
               bufferViews=[dict(byteLength=128)],
               textures=[dict(source=i) for i in [0,0,1]],
               animations=[dict(name="Walk",samplers=[dict(input=2)])])
    save()
    before = src.read_bytes()
    d = run(0, src)
    assert src.read_bytes() == before
    assert (d["meshes"],d["vertices"],d["triangles"]) == (1,4,2)
    assert d["dimensions"] == [2,6,3]
    assert d["animations"] == [dict(name="Walk", seconds=2.5)]
    assert (d["textures"],d["texture_bytes"],d["unknown_image_sizes"]) == (3,128,1)
    doc["extensionsRequired"] = ["EXT_meshopt_compression"]
    doc["extensionsUsed"] = ["KHR_draco_mesh_compression","KHR_materials_unlit"]
    doc["meshes"][0]["primitives"][0]["mode"] = 5
    save()
    d = run(1, src)
    assert len(d["warnings"]) == 2 and d["triangles"] == 4
    assert "EXT_meshopt_compression" in d["warnings"][0]
    assert "KHR_draco_mesh_compression" in d["warnings"][1]
    src.write_bytes(before[:-1])
    run(1, src)
    print("OK")
