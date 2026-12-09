import sherpa_onnx, soundfile as sf, sys, json
D='sherpa-onnx-whisper-turbo/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'turbo-encoder.int8.onnx',decoder=D+'turbo-decoder.int8.onnx',tokens=D+'turbo-tokens.txt',language='da',task='transcribe',num_threads=8)
y,sr=sf.read('mix16.wav',dtype='float32')
def dec(a,b):
    s=rec.create_stream(); 
    try: s.set_option("max_tokens_per_second","25")
    except Exception: pass
    s.accept_waveform(sr,y[int(a*sr):int(b*sr)]); rec.decode_stream(s); return s.result.text
if __name__=='__main__':
    st=float(sys.argv[1]); en=float(sys.argv[2]); step=float(sys.argv[3]); win=float(sys.argv[4])
    x=st
    while x<en:
        print(f"{x:6.2f}", dec(x,x+win), flush=True); x+=step
