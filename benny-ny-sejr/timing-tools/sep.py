import sherpa_onnx as s, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=s.OfflineSourceSeparationConfig(model=s.OfflineSourceSeparationModelConfig(spleeter=s.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=s.OfflineSourceSeparation(cfg)
a,sr=sf.read('seg.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(a.T))
v=out.stems[0].data
print(v.shape, out.sample_rate)
sf.write('vocals.wav',np.asarray(v).T,out.sample_rate)
