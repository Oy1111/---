"""plader i dobbelt størrelse (realesr x4 og ned til 2x), så kameraet kan gå tæt på: python3 plader.py pl pl2"""
import sys,os,glob,cv2,numpy as np,torch,torch.nn as nn
sys.path.insert(0,'/home/user/---/.claude/skills/lyrik-videos-dk/stile'); from ai_video import CA
a,b=sys.argv[1:3]; os.makedirs(b,exist_ok=True); F=[f for f in glob.glob(a+'/*.png') if not os.path.exists(b+'/'+os.path.basename(f))]
if not F: sys.exit()
torch.set_num_threads(int(os.environ.get('TR',2))); L=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
for _ in range(32): L+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
n=nn.Module(); n.body=nn.ModuleList(L+[nn.Conv2d(64,48,3,1,1)]); n.load_state_dict(torch.load(CA+'/realesr-general-x4v3.pth',map_location='cpu')['params']); n.eval().to(torch.bfloat16)
for f in F:
    I=cv2.imread(f)[...,::-1].copy(); x=torch.from_numpy(I).permute(2,0,1)[None].float()/255
    with torch.inference_mode():
        o=x.to(torch.bfloat16)
        for l in n.body: o=l(o)
        o=nn.functional.pixel_shuffle(o.float(),4)+nn.functional.interpolate(x,scale_factor=4,mode='nearest')
    o=(o[0].clamp(0,1).permute(1,2,0).numpy()*255+.5).astype(np.uint8); cv2.imwrite(b+'/'+os.path.basename(f),cv2.resize(o,(I.shape[1]*2,I.shape[0]*2),interpolation=cv2.INTER_AREA)[...,::-1]); print(os.path.basename(f),flush=True)
