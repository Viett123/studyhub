# keeps the narration cache warm: voices every line of every finished script, again whenever scripts change
import sys, json, hashlib, time, fcntl, os
from pathlib import Path
T=Path(__file__).resolve().parent; sys.path.insert(0,str(T)); import micro
course=sys.argv[1]                                       # python3 batch_voice.py ics
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
os.nice(10)
S=T/'specs'; C=micro.TTS/'lines'; stop=micro.HOME/'warm.stop'; stop.unlink(missing_ok=True)
k=Kokoro(str(micro.TTS/'kokoro-v1.0.onnx'),str(micro.TTS/'voices-v1.0.bin')); n=0
while not stop.exists():
    todo=[]
    for f in sorted(S.glob(f'{course}-*.json'), key=lambda p:p.stat().st_mtime):
        if time.time()-f.stat().st_mtime<120: continue      # still being written
        try: sp=json.loads(f.read_text())
        except Exception: continue
        for l in sp['lines']:
            t=micro.speak(l['say'],course); p=C/(hashlib.sha1(f"{sp.get('voice','am_adam')}|{sp.get('speed',0.93)}|{t}".encode()).hexdigest()[:16]+'.wav')
            if not p.exists(): todo.append((t,p,sp.get('voice','am_adam'),sp.get('speed',0.93)))
    print(time.strftime('%H:%M:%S'),'left',len(todo),'made',n,flush=True)
    if not todo: time.sleep(10); continue
    for t,p,v,sp in todo[:25]:
        if stop.exists(): break
        with open(micro.HOME/'.tts.lock','w') as lk:
            fcntl.flock(lk,fcntl.LOCK_EX); s,sr=k.create(t,voice=v,speed=sp,lang='en-us')
        i=np.where(np.abs(s)>0.01)[0]; tmp=p.with_name(p.stem+'.tmp.wav'); sf.write(tmp,s[max(0,i[0]-int(.03*sr)):i[-1]+int(.08*sr)],sr); tmp.replace(p); n+=1
