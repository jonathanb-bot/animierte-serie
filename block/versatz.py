"""Prüft, ob Bild und Ton zusammenlaufen: vergleicht jeden Schnitt im fertigen Video mit der Stelle aus szene.js/plan_final.json (22.12.).
    python3 block/versatz.py video.mp4 quer-qNN   → [(Sekunde, Abweichung in Bildern), …]; Code 1, wenn mehr als 2 Bilder daneben"""
import subprocess,sys,re,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
import os; B=os.path.dirname(os.path.abspath(__file__))+'/'
def cuts(v):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',v,'-an','-vf','scale=64:36','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE); r=p.stdout.read(); F=np.frombuffer(r,np.uint8).reshape(-1,36*64).astype(np.int16)
    return abs(np.diff(F,axis=0)).mean(1)
def lauf(a):
    v,q=a; z=json.load(open(B+q+'/plan_final.json'))['zeilen']; E=[x['start']+x['dauer'] for x in z]; s=open(B+q+'/szene.js').read()
    d=cuts(v); out=[]
    for i,c in re.findall(r'^sh\(E\[(\d+)\] \+ ([\d.]+)',s,re.M):
        n=int(np.ceil((E[int(i)]+float(c))*30-1e-6)); lo=max(0,n-25); w=d[lo:n+25]
        if len(w)<10: continue
        k=int(w.argmax()); 
        if w[k]>18 and w[k]>3*np.median(w)+5: out.append((round(n/30),lo+k+1-n))
    return v,out
v,o=lauf((sys.argv[1],sys.argv[2])); m=float(np.median([abs(x) for _,x in o[-25:]])); print(o); print('Abweichung am Ende (Median):',m,'Bilder'); sys.exit(1 if m>2 else 0)
