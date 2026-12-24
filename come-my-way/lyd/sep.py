"""skiller stemmen fra musikken: python3 sep.py 0 2 og python3 sep.py 1 2 (to halvdele), og saet dem sammen til vokal.wav"""
import sherpa_onnx, soundfile as sf, numpy as np, sys
d='sherpa-onnx-spleeter-2stems-fp16/'      # modellen: github.com/k2-fsa/sherpa-onnx, udgivelsen source-separation-models
c=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d+'vocals.fp16.onnx',accompaniment=d+'accompaniment.fp16.onnx'),num_threads=2,provider='cpu'))
s=sherpa_onnx.OfflineSourceSeparation(c); a,sr=sf.read('full.wav',dtype='float32',always_2d=True); n=len(a); k=int(sys.argv[1]); K=int(sys.argv[2]); i0=max(0,n*k//K-sr); i1=min(n,n*(k+1)//K+sr)
o=s.process(sample_rate=sr,samples=a[i0:i1].T.copy()); np.save('v%d.npy'%k,np.array(o.stems[0].data).T.astype(np.float32)); np.save('i%d.npy'%k,np.array(o.stems[1].data).T.astype(np.float32)); print(k,i0,i1,o.sample_rate)
