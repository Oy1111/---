import sherpa_onnx as so, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(spleeter=so.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=so.OfflineSourceSeparation(cfg)
a,sr=sf.read('full44.wav',dtype='float32')
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(a.T))
v=out.stems[0].data
print(type(v), np.array(v).shape)
sf.write('vocals.wav',np.array(v).T,out.sample_rate)
