import json
import subprocess
import tempfile
from pathlib import Path

tool = Path(__file__).resolve().with_name('mp4-iphone')


def check(*args, code=0):
    p = subprocess.run([tool, '--json', *args], capture_output=True, text=True)
    assert p.returncode == code, (p.returncode, p.stderr, p.stdout[:200])
    return json.loads(p.stdout)


check(code=2)
check('https://example.invalid/private', code=1)
for flag in ('--version', '--help'):
    subprocess.run([tool, flag], stdout=subprocess.DEVNULL, check=True)
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)

    src = d/'private.mp4'
    out = d/'out.mp4'
    subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','color=s=64x96:r=75:d=0.4','-f','lavfi','-i','sine=d=0.4','-c:v','mpeg4','-c:a','mp3',src],check=True)
    old = src.read_bytes()
    r = check(src,code=1)
    assert not r['before']['faststart'] and len(r['before']['issues'])==4 and 'private' not in str(r)
    check(src,'--fix',src,'--force',code=1)
    assert check(src,'--fix',out)['after']['faststart']
    assert check(out)['before']['audio']==['aac']
    out.write_bytes(b'old')
    check(src,'--fix',out,code=1)
    assert out.read_bytes()==b'old'
    check(src,'--fix',out,'--force')
    assert src.read_bytes()==old
    check(out,'--force',code=2)
