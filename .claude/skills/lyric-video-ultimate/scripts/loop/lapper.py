"""lapper.py UD.mp4 BITRATE fil@første[:fra-til] ... – samler bidder og rettede lapper til én film uden lyd, billednøjagtigt og kun kodet én gang.
"første" er filens første billednummer i filmen. ":fra-til" (til er ikke med) vælger en del; uden den bruges hele filen.
Fx: python3 lapper.py film.mp4 11600k del00.mp4@0:0-44 pakke.mp4@44 del01.mp4@138    Stopper, hvis der mangler eller er for mange billeder."""
import subprocess,sys,json,re,os
from concurrent.futures import ThreadPoolExecutor as T
if len(sys.argv)<4: sys.exit(__doc__)
def antal(f): return int(json.loads(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','json',f],capture_output=True,text=True,check=True).stdout)['streams'][0]['nb_read_packets'])
S=[];n=0
for a in sys.argv[3:]: m=re.fullmatch(r'(.+)@(\d+)(?::(\d+)-(\d+))?',a) or sys.exit('forstår ikke '+a);S.append([m[1],int(m[2]),m[3],m[4]])
K=list(T(4).map(antal,[s[0] for s in S]))
for s,k in zip(S,K):
    f,o=s[:2];a,b=(int(s[2]),int(s[3])) if s[2] else (o,o+k);s[2:]=[a,b]
    if a!=n: sys.exit(f'{f}: starter ved billede {a}, men filmen er nået til {n}')
    if a<o or b>o+k: sys.exit(f'{f}: har kun billede {o}-{o+k}')
    n=b
F=';'.join(f'[{i}:v]trim=start_frame={a-o}:end_frame={b-o},setpts=PTS-STARTPTS[s{i}]' for i,(f,o,a,b) in enumerate(S))+';'+''.join(f'[s{i}]' for i in range(len(S)))+f'concat=n={len(S)}:v=1:a=0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]'
U=f'{sys.argv[1]}.{os.getpid()}.mp4'                          # egen fil først: to samlinger på samme tid kan ellers skrive i den samme
subprocess.run(['ffmpeg','-y','-loglevel','error',*[q for s in S for q in('-i',s[0])],'-filter_complex',F,'-map','[v]','-an','-c:v','libx264','-preset','medium','-b:v',sys.argv[2],'-maxrate','19M','-bufsize','38M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-r','30','-movflags','+faststart',U],check=True)
os.replace(U,sys.argv[1]);k=antal(sys.argv[1]);print(f'{sys.argv[1]}: {k} billeder = {k/30:.4f} s'+('' if k==n else f'  FEJL: skulle være {n}'))
