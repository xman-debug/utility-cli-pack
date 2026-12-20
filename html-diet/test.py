import json
import subprocess
import tempfile
from pathlib import Path

tool = Path(__file__).resolve().with_name('html-diet')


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

    p = d/'x.html'
    b = '<style>a{background:url(data:image/png;base64,YQ==)}</style>\r\n<script>日本</script><img src="https://secret.test/?key=private">'.encode()
    p.write_bytes(b)
    r = check(p,'--budget','2MB')
    assert r['total_bytes']==len(b) and r['script_bytes']==6
    assert r['counts']=={'image/png':1} and r['assets'][0]['bytes']==26
    assert r['references'][0]['line']==2 and 'secret' not in str(r)
    assert r['candidates'][0]['type']=='style'
    assert check(p,'--budget','1',code=1)['over_bytes']==len(b)-1
    check(p,'--budget','bad',code=2)
    assert p.read_bytes()==b
