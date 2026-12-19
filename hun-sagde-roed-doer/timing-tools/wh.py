import sherpa_onnx, soundfile as sf, numpy as np, sys
M='/tmp/claude-0/s/123556048734/scratchpad/models/sherpa-onnx-whisper-turbo/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'turbo-encoder.int8.onnx',decoder=M+'turbo-decoder.int8.onnx',tokens=M+'turbo-tokens.txt',language='da',task='transcribe',num_threads=4)
y,sr=sf.read('/tmp/claude-0/s/123556048734/scratchpad/hs/full16.wav',dtype='float32')
def dec(a,b):
    s=rec.create_stream(); 
    try: s.set_option("max_tokens_per_second","25")
    except Exception: pass
    s.accept_waveform(sr,y[int(a*sr):int(b*sr)]); rec.decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    a0,a1,step=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3])
    x=a0
    while x<a1:
        print(f"{x:7.2f}  {dec(x,x+step)}",flush=True); x+=step
