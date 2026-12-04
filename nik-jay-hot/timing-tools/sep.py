import sherpa_onnx as so, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(spleeter=so.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=2))
sp=so.OfflineSourceSeparation(cfg)
a,sr=sf.read('mix44.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(a.T))
v=out.stems[0].data
sf.write('vocals.wav',np.asarray(v).T,out.sample_rate);print('ok')
