#!/usr/bin/env python3
"""AI-VIDEO, lavet her på maskinen: gratis, uden konto og uden nøgle (brugeren 2026-12-31: "så den altid genererer videoer, hvis den har brug for det").
  python3 stile/ai_video.py plan.json mappe          alle klip i planen. Start det i BAGGRUNDEN med det samme, og byg scenerne imens
  python3 stile/ai_video.py "prompt på engelsk" mappe/navn.mp4 [start.jpg]     ét klip
plan.json:  [{"navn":"bil", "prompt":"A black Mercedes …", "sek":1.9, "seed":7, "start":"foto.jpg", "slut":"foto2.jpg"}, …]     alt efter prompt er frivilligt
  start/slut: et billede af en TING eller et STED, som klippet begynder eller ender på (så er bilen, gaden og farverne de rigtige). ALDRIG et foto af rapperen eller andre rigtige mennesker
Skriver navn.mp4 (1080x1920, 30 billeder/s, uden lyd) og navn.jpg (seks billeder) for hvert klip. Klip, der findes, springes over, så den kan startes igen.
Tid på 4 kerner: første gang ca. 1 minut til at hente modellen (16 GB, LTX-Video 2B 0.9.8), derefter knap 3 minutter pr. klip på 1,9 s. Regler, prompts og fælder: references/ai-video.md"""
import sys,os,json,time,subprocess,re
CA=os.path.join(os.environ.get('XDG_CACHE_HOME',os.path.expanduser('~/.cache')),'lyrik-videos-dk','ai'); W,H,FPS=480,832,30
LT,T5='Lightricks/LTX-Video','city96/t5-v1_1-xxl-encoder-bf16'; CK='ltxv-2b-0.9.8-distilled.safetensors'
FILER=[(LT,CK),(T5,'model.safetensors'),(T5,'config.json')]+[(LT,'tokenizer/'+x) for x in('spiece.model','tokenizer_config.json','special_tokens_map.json','added_tokens.json')]+[(LT,x) for x in('scheduler/scheduler_config.json','transformer/config.json')]
SR='https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth'
NEJ=re.compile(r'\b(nude|naked|topless|lingerie|bikini|sexy|sensual|erotic)\b',re.I)
def sti(r,f): return os.path.join(CA,r.split('/')[1],f)
def klargoer():
    os.makedirs(CA,exist_ok=True)
    try: import diffusers,transformers,sentencepiece,accelerate
    except ImportError: print('installerer pakkerne …',flush=True); subprocess.run([sys.executable,'-m','pip','install','-q','diffusers','transformers','accelerate','sentencepiece','safetensors','huggingface_hub[hf_xet]'],check=True)
    m=[j for j in FILER if not os.path.exists(sti(*j))]
    if m:
        import shutil; fri=shutil.disk_usage(CA).free/1e9
        if fri<18 and any('model' in j[1] or CK in j[1] for j in m): print(f'OBS: kun {fri:.0f} GB ledig plads, og modellen fylder 16. Slet store filer, du selv har lavet',flush=True)
        from huggingface_hub import hf_hub_download as h; from concurrent.futures import ThreadPoolExecutor as T; t=time.time()
        with T(3) as p: list(p.map(lambda j:h(j[0],j[1],local_dir=os.path.join(CA,j[0].split('/')[1])),m))
        print(f'modellen er hentet ({time.time()-t:.0f} s)',flush=True)
    f=CA+'/realesr-general-x4v3.pth'
    if not os.path.exists(f): subprocess.run(['curl','-sL','--retry','3','-o',f+'.del',SR],check=True); os.replace(f+'.del',f)
def tekster(P,mappe):                                 # egen proces: tekst-modellen fylder 9 GB og skal være væk, før video-modellen regner
    import torch; from transformers import T5EncoderModel,T5TokenizerFast
    tok=T5TokenizerFast.from_pretrained(os.path.join(CA,'LTX-Video','tokenizer')); m=T5EncoderModel.from_pretrained(os.path.join(CA,T5.split('/')[1]),dtype=torch.bfloat16).eval()
    for q in P:
        x=tok(q['prompt'],padding='max_length',max_length=160,truncation=True,return_tensors='pt')
        with torch.inference_mode(): torch.save((m(x.input_ids,attention_mask=x.attention_mask).last_hidden_state.clone(),x.attention_mask),f"{mappe}/.{q['navn']}.pt")
def beskaer(f):
    from PIL import Image,ImageOps; I=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); return ImageOps.fit(I,(W,H),Image.LANCZOS)
def opskaler(V,ud):
    """til 1080x1920 med realesr (fire gange op og ned igen). Kornet lægges på i videoens egen motor"""
    import torch,torch.nn as nn,numpy as np,cv2; L=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
    for _ in range(32): L+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
    n=nn.Module(); n.body=nn.ModuleList(L+[nn.Conv2d(64,48,3,1,1)]); n.load_state_dict(torch.load(CA+'/realesr-general-x4v3.pth',map_location='cpu')['params']); n.eval().to(memory_format=torch.channels_last); ps=nn.PixelShuffle(4)
    n.to(torch.bfloat16); b=round(H*9/16/2)*2; x0=(W-b)//2; from concurrent.futures import ThreadPoolExecutor as T        # ren bf16 og fire billeder ad gangen er en tredjedel hurtigere end autocast
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',ud],stdin=subprocess.PIPE)
    def ud_(R):
        for o in R: p.stdin.write((cv2.resize(o,(1080,1920),interpolation=cv2.INTER_AREA)*255+.5).astype(np.uint8).tobytes())
    with torch.inference_mode(),T(1) as ex:
        k=None
        for i in range(0,len(V),4):
            x=torch.from_numpy(np.ascontiguousarray(V[i:i+4,:,x0:x0+b])).permute(0,3,1,2).float().div(255); o=x.to(torch.bfloat16).contiguous(memory_format=torch.channels_last)
            for l in n.body: o=l(o)
            R=(ps(o.float())+nn.functional.interpolate(x,scale_factor=4,mode='nearest')).clamp(0,1).permute(0,2,3,1).contiguous().numpy()
            if k: k.result()
            k=ex.submit(ud_,R)
        k.result()
    p.stdin.close(); assert p.wait()==0,'ffmpeg fejlede'
def lav(P,mappe):
    import torch,numpy as np,cv2; from diffusers import LTXConditionPipeline,LTXVideoTransformer3DModel,AutoencoderKLLTXVideo,FlowMatchEulerDiscreteScheduler; from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
    import diffusers; diffusers.utils.logging.set_verbosity_error(); torch.set_num_threads(os.cpu_count()); c=sti(LT,CK)
    p=LTXConditionPipeline(scheduler=FlowMatchEulerDiscreteScheduler.from_pretrained(sti(LT,'scheduler'),use_dynamic_shifting=False,shift=1.0,shift_terminal=None),vae=AutoencoderKLLTXVideo.from_single_file(c,torch_dtype=torch.bfloat16),text_encoder=None,tokenizer=None,transformer=LTXVideoTransformer3DModel.from_single_file(c,config=sti(LT,'transformer'),torch_dtype=torch.bfloat16)); p.set_progress_bar_config(disable=True)
    for i,q in enumerate(P):
        t=time.time(); F=max(9,min(121,round(q.get('sek',1.9)*FPS/8)*8+1)); e,m=torch.load(f"{mappe}/.{q['navn']}.pt"); B=[]
        if q.get('start'): B.append(LTXVideoCondition(image=beskaer(q['start']),frame_index=0))
        if q.get('slut'): B.append(LTXVideoCondition(image=beskaer(q['slut']),frame_index=F-1))
        V=p(conditions=B or None,prompt_embeds=e.to(torch.bfloat16),prompt_attention_mask=m,width=W,height=H,num_frames=F,frame_rate=FPS,timesteps=[1000,993,987,981,975,909,725,.03],guidance_scale=1.,image_cond_noise_scale=0.,decode_timestep=.05,decode_noise_scale=.025,generator=torch.Generator().manual_seed(q.get('seed',7)),output_type='np').frames[0]
        V=(V*255).round().astype(np.uint8); ud=f"{mappe}/{q['navn']}"; cv2.imwrite(ud+'.jpg',np.hstack([cv2.resize(V[j],(270,468),interpolation=cv2.INTER_AREA)[...,::-1] for j in np.linspace(0,len(V)-1,6).astype(int)])); g=time.time(); opskaler(V,ud+'.del.mp4'); os.replace(ud+'.del.mp4',ud+'.mp4'); os.remove(f"{mappe}/.{q['navn']}.pt")
        print(f"{i+1}/{len(P)} {q['navn']}: {len(V)/FPS:.1f} s video, {g-t:.0f} s at lave + {time.time()-g:.0f} s at gøre skarp -> {ud}.mp4 (se {ud}.jpg)",flush=True)
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2: sys.exit(__doc__)
    if a[0]=='--trin': (tekster if a[1]=='tekst' else lav)(json.load(open(a[2])),a[3]); sys.exit()
    if a[0].endswith('.json'): P,mappe=json.load(open(a[0])),a[1]
    else: mappe=os.path.dirname(a[1]) or '.'; P=[dict(navn=re.sub(r'\.mp4$','',os.path.basename(a[1])),prompt=a[0],**({'start':a[2]} if len(a)>2 else {}))]
    d=[q['navn'] for q in P if NEJ.search(q['prompt'])]
    if d: sys.exit('Nøgne eller sexede billeder laves ikke. Ret prompten: '+', '.join(d))
    os.makedirs(mappe,exist_ok=True); P=[q for q in P if not os.path.exists(f"{mappe}/{q['navn']}.mp4")]
    if not P: sys.exit('Alle klip findes allerede')
    print(f'{len(P)} klip, ca. {3*len(P):.0f} minutter',flush=True); klargoer(); f=mappe+'/.plan.json'; json.dump(P,open(f,'w'))
    for trin in('tekst','film'): subprocess.run([sys.executable,os.path.abspath(__file__),'--trin',trin,f,mappe],check=True,env={**os.environ,'TRANSFORMERS_VERBOSITY':'error','HF_HUB_DISABLE_PROGRESS_BARS':'1','PYTHONWARNINGS':'ignore'})
    os.remove(f); print('FÆRDIG. Se hvert .jpg-ark: forkert form, skrift, hænder eller en krop uden tøj = nyt seed eller ny prompt, aldrig i videoen')
