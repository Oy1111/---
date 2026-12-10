import sherpa_onnx as so, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(spleeter=so.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=so.OfflineSourceSeparation(cfg)
y,sr=sf.read('song44.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(y.T))
v=out.stems[0].data
print(type(v), np.array(v).shape, out.sample_rate)
sf.write('vocals44.wav',np.array(v).T,out.sample_rate)
