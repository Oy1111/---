import sherpa_onnx, soundfile as sf, numpy as np
M='/tmp/claude-0/s/918932066187/scratchpad/models/sherpa-onnx-spleeter-2stems-fp16/'
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=M+'vocals.fp16.onnx',accompaniment=M+'accompaniment.fp16.onnx'),num_threads=4))
sp=sherpa_onnx.OfflineSourceSeparation(cfg)
y,sr=sf.read('sec44.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=y.T.copy())
v=out.stems[0].data
print(v.shape, out.sample_rate)
sf.write('vocals.wav',v.T,out.sample_rate)
