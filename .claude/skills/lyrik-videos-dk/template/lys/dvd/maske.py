import sys,cv2,numpy as np,onnxruntime as ort,glob
o=ort.SessionOptions(); o.intra_op_num_threads=1; s=ort.InferenceSession('rvm.onnx',o,providers=['CPUExecutionProvider'])
for n in sys.argv[1:]:
    F=sorted(q for q in glob.glob(f'pl/{n}/*.jpg')); r=[np.zeros((1,1,1,1),'f4')]*4
    for j,q in enumerate([F[0]]*4+F):
        I=cv2.imread(q)[...,::-1].astype('f4')/255; fg,a,*r=s.run(None,{'src':I.transpose(2,0,1)[None],**{f'r{i+1}i':r[i] for i in range(4)},'downsample_ratio':np.array([.4],'f4')})
        if j>=4: cv2.imwrite(q[:-4]+'_m.png',(a[0,0]*255).astype('u1'))
    print(n,flush=True)
