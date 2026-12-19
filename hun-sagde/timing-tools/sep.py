import sherpa_onnx, soundfile as sf, numpy as np
M='/tmp/claude-0/s/123556048734/scratchpad/models/sherpa-onnx-spleeter-2stems-fp16/'
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=M+'vocals.fp16.onnx',accompaniment=M+'accompaniment.fp16.onnx'),num_threads=1))
sp=sherpa_onnx.OfflineSourceSeparation(cfg)
y,sr=sf.read('seg.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=np.ascontiguousarray(y.T))
v=out.stems[0].data; sf.write('vocals.wav',np.asarray(v).T,out.sample_rate); print('ok',out.sample_rate)
