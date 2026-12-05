import sherpa_onnx as so, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(spleeter=so.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=2))
sp=so.OfflineSourceSeparation(cfg)
a,sr=sf.read('full44.wav',dtype='float32')
a=a[int(10*sr):int(75*sr)]
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(a.T))
v=out.stems[0].data
sf.write('vocals_seg.wav',np.asarray(v).T,out.sample_rate)
print('ok',out.sample_rate)
