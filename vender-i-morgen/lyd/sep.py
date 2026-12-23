import sherpa_onnx, soundfile as sf, numpy as np
d='mdl/sherpa-onnx-spleeter-2stems-fp16/'
c=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4,provider='cpu'))
s=sherpa_onnx.OfflineSourceSeparation(c)
a,sr=sf.read('full.wav',dtype='float32',always_2d=True)
a=a.T.copy()
o=s.process(sample_rate=sr,samples=a)
sf.write('vocals.wav',np.array(o.stems[0].data).T,o.sample_rate)
sf.write('inst.wav',np.array(o.stems[1].data).T,o.sample_rate)
