# skift billeder ud i en faerdig del: bytdel.py del.mp4 foerste_billede ud.mp4 fix.mp4 foerste [fix2 foerste2 ...]
import sys,cv2,subprocess
d,o,u=sys.argv[1],int(sys.argv[2]),sys.argv[3]; N={}
for f,a in zip(sys.argv[4::2],sys.argv[5::2]):
    c=cv2.VideoCapture(f); i=int(a)
    while (q:=c.read())[0]: N[i]=q[1]; i+=1
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',u],stdin=subprocess.PIPE)
c=cv2.VideoCapture(d); n=o
while (q:=c.read())[0]: p.stdin.write(N.pop(n,q[1]).tobytes()); n+=1
p.stdin.close(); p.wait(); print(u,n-o,'billeder, ubrugte',len(N))
