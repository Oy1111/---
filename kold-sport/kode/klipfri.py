"""klipper personen fri af coveret (farve + alpha): python3 -I klipfri.py model.onnx foto/ cut/ navn ...   (BiRefNet-portrait, MIT)"""
import cv2,numpy as np,onnxruntime as ort,time,sys
M,F,C=sys.argv[1:4];o=ort.SessionOptions();o.intra_op_num_threads=3;o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False;s=ort.InferenceSession(M,o,providers=['CPUExecutionProvider']);i=s.get_inputs()[0].name
for n in sys.argv[4:]:
    t=time.time();a=cv2.imread(f'{F}/{n}.jpg');x=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=s.run(None,{i:x})[-1].squeeze();y=1/(1+np.exp(-y)) if y.min()<-.01 or y.max()>1.01 else y;h=min(2000,a.shape[0]);a=cv2.resize(a,(h,h),interpolation=cv2.INTER_AREA);m=cv2.resize(y,(h,h),interpolation=cv2.INTER_CUBIC).clip(0,1);cv2.imwrite(f'{C}/{n}.png',np.dstack([a,(m*255).astype(np.uint8)]));print(n,h,'%.1f s'%(time.time()-t),flush=True)
