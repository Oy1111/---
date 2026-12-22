# npz (MakeHuman compiled) -> obj ved siden af mhclo
import numpy as np,os,glob,re
R='mhdeb/usr/share/makehuman/data/'
for d in ['clothes/*','hair/short0*','eyes/*-poly','eyebrows/eyebrow010','eyebrows/eyebrow001','eyelashes/eyelashes01']:
    for m in glob.glob(R+d+'/*.mhclo'):
        o=re.search(r'^obj_file\s+(\S+)',open(m,errors='ignore').read(),re.M)
        if not o: print('no obj',m);continue
        op=os.path.join(os.path.dirname(m),o.group(1));nz=os.path.splitext(op)[0]+'.npz'
        if os.path.exists(op) or not os.path.exists(nz): continue
        z=np.load(nz);c,t,f,u=z['coord'],z['texco'],z['fvert'],z['fuvs']
        with open(op,'w') as h:
            h.write('o mesh\n');h.writelines('v %.5f %.5f %.5f\n'%tuple(v) for v in c);h.writelines('vt %.5f %.5f\n'%tuple(v) for v in t)
            for a,b in zip(f,u):
                n=4 if a[3]!=a[0] and a[3]!=a[2] else 3
                h.write('f '+' '.join(f'{a[k]+1}/{b[k]+1}' for k in range(n))+'\n')
        print(op,len(c),len(f))
