import sherpa_onnx, soundfile as sf, numpy as np, subprocess
d='/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/'
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=4))
sp=sherpa_onnx.OfflineSourceSeparation(cfg)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','../public/bigspender.mp3','-t','70','-ar','44100','mix.wav'])
a,sr=sf.read('mix.wav',dtype='float32',always_2d=True)
out=sp.process(sample_rate=sr,samples=a.T.copy())
v=np.array(out.stems[0].data)
print(v.shape)
sf.write('vocals.wav',v.T if v.shape[0]==2 else v,out.sample_rate)
