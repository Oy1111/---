"""realesr-general-x4v3 (BSD-3) på CPU. bf16 og channels_last gør det 6 gange hurtigere: 1-2 s pr. billede pr. kerne."""
import os,torch,torch.nn as nn,numpy as np,cv2,sys,time
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b.append(nn.Conv2d(nf,3*up*up,3,1,1)); s.body=nn.ModuleList(b); s.up=up; s.ps=nn.PixelShuffle(up)
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.ps(o)+nn.functional.interpolate(x,scale_factor=s.up,mode='nearest')
_n=None
def net():
    global _n
    if _n is None:
        _n=Net(); _n.load_state_dict(torch.load(os.environ['ROD']+'/realesr-general-x4v3.pth',map_location='cpu')['params']); _n.eval(); _n=_n.to(memory_format=torch.channels_last)
    return _n
@torch.inference_mode()
def op(I):
    x=torch.from_numpy(I[...,::-1].copy()).permute(2,0,1)[None].float()/255
    x=x.to(memory_format=torch.channels_last); n=net(); o=x
    with torch.autocast('cpu',torch.bfloat16):
        for l in n.body: o=l(o)
    return ((n.ps(o.float())+nn.functional.interpolate(x,scale_factor=n.up,mode='nearest'))[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]*255+.5).astype(np.uint8)
