# renders every finished film (narration cached, spec newer than the film), N at a time, in plan order
import json, os, re, subprocess, sys, time, hashlib
from pathlib import Path
T=Path(__file__).resolve().parent; sys.path.insert(0,str(T)); import micro
course=sys.argv[1]; H=T.parents[1]                        # python3 batch_render.py ics [N at a time] [ids...]
S=H/'tools/reels/specs'; D=H/'content/media/reels'; C=micro.TTS/'lines'; N=int(sys.argv[2]) if len(sys.argv)>2 else 1
plan=[l.split('|')[0].split('(')[0].strip() for l in ''.join(p.read_text() for p in sorted((T/'micro').glob('PLAN*.md'))).splitlines() if l.startswith(course+'-')]
ids=sorted([p.stem for p in S.glob(course+'-*.json')], key=lambda i:(next((k for k,p in enumerate(plan) if i==p or i[:-1]==p),999),i))
only=set(sys.argv[3:]); ids=[i for i in ids if not only or i in only]
def ready(i):
    f=S/f'{i}.json'; sp=json.loads(f.read_text()); m=D/f'{i}.mp4'
    if m.exists() and m.stat().st_mtime>f.stat().st_mtime: return None
    return all((C/(hashlib.sha1(f"{sp.get('voice','am_adam')}|{sp.get('speed',0.93)}|{micro.speak(l['say'],course)}".encode()).hexdigest()[:16]+'.wav')).exists() for l in sp['lines'])
run={}; stop=(micro.HOME/'render.stop'); stop.unlink(missing_ok=True); done=0; bad={}
while True:
    for i,(p,t) in list(run.items()):
        if p.poll() is not None:
            out=(p.stdout.read() or '').strip().splitlines(); print(time.strftime('%H:%M:%S'),i,'OK' if p.returncode==0 else 'FAILED',out[-1] if out else '',flush=True); done+=p.returncode==0; run.pop(i)
            if p.returncode: bad[i]=bad.get(i,0)+1
    todo=[i for i in ids if i not in run and bad.get(i,0)<2]; st={i:ready(i) for i in todo}
    if not run and all(v is None for v in st.values()) or stop.exists() and not run: break
    if not stop.exists():
        for i in todo:
            if len(run)>=N: break
            if st[i]: run[i]=(subprocess.Popen(['nice','-n','5','python3',str(H/'tools/reels/micro.py'),str(S/f'{i}.json'),'--final'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True),time.time())
    time.sleep(2)
print('finished',done,'bad',bad,flush=True)
