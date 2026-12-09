import sherpa_onnx, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=sherpa_onnx.OfflineSourceSeparation(cfg)
a,sr=sf.read('s44.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=a.T.copy())
v=out.stems[0].data
sf.write('vocals.wav',v.T,out.sample_rate)
print('ok',v.shape)
