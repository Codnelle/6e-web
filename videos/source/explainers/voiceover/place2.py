# usage: place2.py vo.mp3 out.wav "b1,b2,b3,b4,b5" "s1,...,s6"   (paragraph breaks in the 1.06x take, start times in video)
import sys,subprocess,numpy as np
src,out=sys.argv[1],sys.argv[2];B=[float(v) for v in sys.argv[3].split(',')];S=[float(v) for v in sys.argv[4].split(',')]
sr=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-af','atempo=1.06','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
thr=np.abs(x).max()*0.02
B=[0]+[b+0.15 for b in B]+[len(x)/sr];y=np.zeros(int(sr*66),dtype=np.float32);t=0
for k in range(6):
    s=x[int(B[k]*sr):int(B[k+1]*sr)];ix=np.where(np.abs(s)>thr)[0];s=s[max(0,ix[0]-300):ix[-1]+3000]
    st=int(S[k]*sr);assert st>=t,(k,st/sr,t/sr);y[st:st+len(s)]=s;t=st+len(s)
    print(f'part {k}: {st/sr:5.1f} - {t/sr:5.1f}')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-',out],input=y.tobytes())
