from io import BytesIO
import wave,json
import numpy as np
from piper import PiperVoice, SynthesisConfig
from pathlib import Path
import math
model = '/home/admin/.local/state/voicevision-platform/models/piper-cs_CZ-kasandra-medium/cs_CZ-kasandra-medium.onnx'
voice=PiperVoice.load(model)
R=22050
from dialog import films
def speak(text):
    stream=BytesIO()
    with wave.open(stream,"wb") as w:
        voice.synthesize_wav(text,w,syn_config=SynthesisConfig(length_scale=.94,noise_scale=.48,noise_w_scale=.43))
    stream.seek(0)
    with wave.open(stream,"rb") as w: a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)
    start=np.flatnonzero(abs(a)>76)
    a=a[max(0,start[0]-1300):start[-1]+2650]
    a-=a.mean()
    a/=max(abs(a).max()/1.03,(np.mean(a**2)**.5)/.147)
    a=np.tanh(a*1.05)
    a[:170]*=np.linspace(0,1,170);a[-170:]*=np.linspace(1,0,170)
    return a
def rest(s):return np.zeros(round(s*R))
def write(path,a):
    with wave.open(path,'wb') as w:
        w.setparams((1,2,R,0,'NONE','not compressed'))
        w.writeframes((np.clip(a,-.995,.995)*32767).astype('<i2').tobytes())
def tone(dur,freq,strength):
    t=np.arange(round(R*dur))/R
    return strength*(np.sin(2*np.pi*freq*t)+.19*np.sin(2*np.pi*freq*2*t))*np.minimum(t/.014,1)*np.exp(-5*t/dur)

for key,slug,title,lines in films:
    print(key,flush=True)
    chap=[]; parts=[];offset=0
    for i,pair in enumerate(lines):
        block=[rest(.6 if i else .85)];clips=[]
        for j,s in enumerate(pair):
            a=speak(s.replace('CGRP','cé gé er pé').replace('E2','é dva').replace('H1','há jedna').replace('IgE','í gé é').replace('cyklooxygenáza','cyklo oxygenáza'))
            clips.append([sum(map(len,block))/R,len(a)/R,s])
            block.extend([a,rest(.46 if j<len(pair)-1 else .78 if i!=len(lines)-1 else 1.7)])
        a=np.hstack(block)
        length=math.ceil(len(a)/R*24)
        a=np.pad(a,(0,round(length*R/24)-len(a)))
        def blend(at,snd):
            j=round(at*R);a[j:j+len(snd)]+=snd
        blend(.12,tone(.63,[329.63,392,493.88,392,329.63,523.25,392,329.63,293.66,392][i%10],.029))
        if i==len(lines)-1:
            for j,f in enumerate((293.66,392,493.88)):
                blend(len(a)/R-1.6+j*.19,tone(1.02,f,.037))
        parts.append(a)
        chap.append(dict(start=offset,frames=length,lines=clips));offset+=length
        print(i,round(length/24,2),'s',flush=True)
    write(key+'.wav',np.hstack(parts))
    Path(key+'.json').write_text(json.dumps(chap,ensure_ascii=False,indent=2))
    print(offset,'frames',offset/24,'s')
