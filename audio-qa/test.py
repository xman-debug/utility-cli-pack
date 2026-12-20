import wave
import struct
import json
import subprocess
import tempfile
from pathlib import Path

tool = Path(__file__).resolve().with_name('audio-qa')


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

    src = d/'private.wav'

    def synth(level):
        with wave.open(str(src),'wb') as w:
            w.setparams((2,2,16000,0,'NONE',''))
            w.writeframes(bytes(6400)+struct.pack('<hh',0,level)*8000+bytes(12800))

    synth(8192)
    raw = src.read_bytes()
    r = check(src)
    assert r['duration_sec']==0.8 and r['leading_silence_sec']==0.1 and r['trailing_silence_sec']==0.2
    assert r['peak_dbfs']==-12.04 and r['rms_dbfs']==-17.09 and not r['clipping']
    for ext in ('.mp3','.ogg'):
        f = src.with_suffix(ext)
        subprocess.run(['ffmpeg','-v','error','-i',src,f],check=True)
        c = check(f)
        assert c['channels']==2 and c['sample_rate']==16000 and abs(c['duration_sec']-0.8)<0.05
        assert 'private' not in str(c)
    assert src.read_bytes()==raw
    synth(32767)
    assert check(src,code=1)['clipping']
    synth(0)
    assert check(src,code=1)['rms_dbfs'] is None
    src.write_bytes(b'broken')
    check(src,code=1)
