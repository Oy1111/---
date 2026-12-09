import sherpa_onnx, soundfile as sf, numpy as np, time
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=sherpa_onnx.OfflineSourceSeparation(cfg)
a,sr=sf.read('song44.wav',dtype='float32')
t=time.time()
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(a.T))
print(time.time()-t, out.sample_rate, len(out.stems))
v=np.array(out.stems[0].data); print(v.shape)
sf.write('vocals.wav',v.T,out.sample_rate)
