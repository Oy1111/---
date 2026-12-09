import sherpa_onnx, soundfile as sf, sys
D='sherpa-onnx-whisper-turbo/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'turbo-encoder.int8.onnx',decoder=D+'turbo-decoder.int8.onnx',tokens=D+'turbo-tokens.txt',language='da',task='transcribe',num_threads=2)
y,sr=sf.read('mix16.wav',dtype='float32')
st=float(sys.argv[1]); en=float(sys.argv[2]); step=float(sys.argv[3])
x=st+step*2
while x<=en:
    s=rec.create_stream(); s.set_option("max_tokens_per_second","25")
    s.accept_waveform(sr,y[int(st*sr):int(x*sr)]); rec.decode_stream(s)
    print(f"{x:6.2f} | {s.result.text}", flush=True); x+=step
