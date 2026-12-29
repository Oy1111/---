import cv2,numpy as np,onnxruntime as ort,sys,time
o=ort.SessionOptions(); o.intra_op_num_threads=4; o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; s=ort.InferenceSession('../models/birefnet.onnx',o,providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name
def maske(I):
    a=cv2.resize(I,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255; a=(a-[.485,.456,.406])/[.229,.224,.225]; r=s.run(None,{n:a.transpose(2,0,1)[None].astype(np.float32)})[-1].squeeze()
    if r.min()<-.01 or r.max()>1.01: r=1/(1+np.exp(-r))
    return cv2.resize(r.astype(np.float32),(I.shape[1],I.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
if __name__=='__main__':
    for f in sys.argv[1:]:
        t=time.time(); ud=f.rsplit('.',1)[0].replace('_f','')+'_m.png'; cv2.imwrite(ud,(maske(cv2.imread(f))*255).astype(np.uint8)); print(ud,round(time.time()-t,1),flush=True)
