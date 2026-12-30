"""python motor/tramos.py voz/X.wav -> lista los tramos hablados (inicio, fin) y lo que entiende un transcriptor."""
import sys, os, glob, subprocess, numpy as np, soundfile as sf
import sherpa_onnx as so
D=os.path.expanduser("~/whisper")
if not glob.glob(D+"/*tokens.txt"):
    os.makedirs(D,exist_ok=True)
    subprocess.run(f"curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C {D} --strip-components=1",shell=True,check=True)
q=lambda n:glob.glob(f"{D}/*{n}*int8.onnx")[0]
asr=so.OfflineRecognizer.from_whisper(encoder=q("encoder"),decoder=q("decoder"),tokens=glob.glob(D+"/*tokens.txt")[0],language="es",task="transcribe",num_threads=2)
x,sr=sf.read(sys.argv[1],dtype="float32"); x=x.mean(1) if x.ndim>1 else x
w=sr//100; e=np.array([np.sqrt(np.mean(x[i:i+w]**2)) for i in range(0,len(x)-w,w)]); v=e>e.max()*.03; i=0
while i<len(v):
    if not v[i]: i+=1; continue
    j=i
    while j<len(v) and v[j:j+22].any(): j+=1
    if j-i>8:
        a,b=i/100,j/100; s=asr.create_stream(); s.accept_waveform(sr,np.concatenate([np.zeros(sr//4,np.float32),x[int(max(0,a-.05)*sr):int((b+.08)*sr)],np.zeros(sr//2,np.float32)])); asr.decode_stream(s); print(f"{a:6.2f} {b:6.2f}  {s.result.text}",flush=True)
    i=j
