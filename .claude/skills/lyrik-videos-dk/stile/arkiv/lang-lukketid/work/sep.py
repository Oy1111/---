import sherpa_onnx, soundfile as sf, numpy as np
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=sherpa_onnx.OfflineSourceSeparation(cfg)
a,sr=sf.read('seg44.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(a.T))
print(out.sample_rate, len(out.stems))
v=np.array(out.stems[0].data); print(v.shape)
sf.write('voc_seg.wav', v.T if v.shape[0]==2 else v, out.sample_rate)
