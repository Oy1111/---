#!/usr/bin/env python3
"""AI-BILLEDER, lavet her på maskinen: gratis, uden konto (brugeren 2026-12-31). Brug dem som plader, lag og startbilleder til stile/ai_video.py.
  python3 stile/ai_billede.py plan.json mappe
plan.json:  [{"navn":"kabine","prompt":"…","b":768,"h":1344,"seed":7}, …]      b/h/seed er frivilligt
"ref":"foto.png" (eller en liste): ret i et billede ("remove the steering wheel, keep everything else identical") eller lav en ny vinkel af den samme ting. Hold det på højst 0,6 megapixel, for det tager plads som et ekstra billede
Modellen er FLUX.2 klein 4B (Apache 2.0). Billeder, der findes, springes over.
GRØN RUDE: skriv "the windshield is a flat solid pure chroma green surface", så kan ruden, spejlet eller skærmen skæres ud, og en video lægges bag. Se references/ai-video.md
ALDRIG rapperen eller andre rigtige mennesker, aldrig nøgne kroppe. Skrift, logoer og penge lægges altid på bagefter i egen motor."""
import sys,os,json,time,subprocess,re,hashlib
sys.path.insert(0,os.path.dirname(os.path.realpath(__file__))); from ai_video import CA,NEJ
R='black-forest-labs/FLUX.2-klein-4B'; D=os.path.join(CA,'klein')
F=['model_index.json','scheduler/scheduler_config.json','text_encoder/config.json','text_encoder/generation_config.json','text_encoder/model.safetensors.index.json','tokenizer/added_tokens.json','tokenizer/chat_template.jinja','tokenizer/merges.txt','tokenizer/special_tokens_map.json','tokenizer/tokenizer.json','tokenizer/tokenizer_config.json','tokenizer/vocab.json','transformer/config.json','vae/config.json','text_encoder/model-00001-of-00002.safetensors','text_encoder/model-00002-of-00002.safetensors','transformer/diffusion_pytorch_model.safetensors','vae/diffusion_pytorch_model.safetensors']
fpt=lambda q,m:f"{m}/.{q['navn']}-{hashlib.md5(q['prompt'].encode()).hexdigest()[:8]}.fpt"          # teksten er regnet ud én gang pr. prompt, så en ny kørsel i en anden rækkefølge koster ingenting
def klargoer():
    try: import diffusers,transformers,accelerate
    except ImportError: subprocess.run([sys.executable,'-m','pip','install','-q','diffusers','transformers','accelerate','sentencepiece','safetensors','huggingface_hub[hf_xet]'],check=True)
    m=[f for f in F if not os.path.exists(os.path.join(D,f))]
    if m:
        from huggingface_hub import hf_hub_download as h; from concurrent.futures import ThreadPoolExecutor as T
        with T(3) as p: list(p.map(lambda f:h(R,f,local_dir=D),m))
def tekster(P,mappe):
    import torch; from transformers import AutoTokenizer,AutoModelForCausalLM; from diffusers import Flux2KleinPipeline
    tok=AutoTokenizer.from_pretrained(D+'/tokenizer'); te=AutoModelForCausalLM.from_pretrained(D+'/text_encoder',dtype=torch.bfloat16).eval()
    p=Flux2KleinPipeline(scheduler=None,vae=None,text_encoder=te,tokenizer=tok,transformer=None)
    for q in P:
        with torch.inference_mode(): e=p.encode_prompt(q['prompt'],device='cpu',max_sequence_length=256)[0]
        torch.save(e.clone(),fpt(q,mappe))
def lav(P,mappe):
    import torch; from PIL import Image; from diffusers import Flux2KleinPipeline,Flux2Transformer2DModel,AutoencoderKLFlux2,FlowMatchEulerDiscreteScheduler; torch.set_num_threads(os.cpu_count())
    p=Flux2KleinPipeline(scheduler=FlowMatchEulerDiscreteScheduler.from_pretrained(D+'/scheduler'),vae=AutoencoderKLFlux2.from_pretrained(D+'/vae',torch_dtype=torch.float32),text_encoder=None,tokenizer=None,transformer=Flux2Transformer2DModel.from_pretrained(D+'/transformer',torch_dtype=torch.bfloat16)); p.set_progress_bar_config(disable=True)
    u=p.vae.decoder.conv_out; ny=u.forward          # VAE'en regner i bf16 (tre gange hurtigere), men det sidste lag i float32, ellers kommer der striber i det mørke
    def sidst(x):
        with torch.autocast('cpu',enabled=False): return ny(x.float())
    u.forward=sidst
    for i,q in enumerate(P):
        t=time.time(); f=fpt(q,mappe); b,h=q.get('b',768),q.get('h',1344)
        r=q.get('ref'); r=[r] if isinstance(r,str) else r; r=[Image.open(x).convert('RGB') for x in r] if r else None          # et eller flere billeder, der skal rettes i eller lignes
        L=p(image=r,prompt_embeds=torch.load(f).to(torch.bfloat16),height=h,width=b,num_inference_steps=4,guidance_scale=1.,generator=torch.Generator().manual_seed(q.get('seed',7)),output_type='latent').images
        g=time.time()
        with torch.inference_mode(),torch.autocast('cpu',torch.bfloat16): I=p.vae.decode(L.float(),return_dict=False)[0]      # latenterne kommer færdigt udpakket ud
        p.image_processor.postprocess(I,output_type='pil')[0].save(f"{mappe}/{q['navn']}.png"); os.remove(f); print(f"{i+1}/{len(P)} {q['navn']} {b}x{h}: {g-t:.0f} s + {time.time()-g:.0f} s",flush=True)
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2: sys.exit(__doc__)
    if a[0]=='--trin': (tekster if a[1]=='tekst' else lav)(json.load(open(a[2])),a[3]); sys.exit()
    P,mappe=json.load(open(a[0])),a[1]; d=[q['navn'] for q in P if NEJ.search(q['prompt'])]
    if d: sys.exit('Nøgne eller sexede billeder laves ikke. Ret prompten: '+', '.join(d))
    os.makedirs(mappe,exist_ok=True); P=[q for q in P if not os.path.exists(f"{mappe}/{q['navn']}.png")]
    if not P: sys.exit('Alle billeder findes allerede')
    klargoer(); f=mappe+'/.bplan.json'
    mangler=[q for q in P if not os.path.exists(fpt(q,mappe))]
    for trin in(['tekst'] if mangler else [])+['billede']:
        json.dump(mangler if trin=='tekst' else P,open(f,'w'))
        subprocess.run([sys.executable,os.path.abspath(__file__),'--trin',trin,f,mappe],check=True,env={**os.environ,'TRANSFORMERS_VERBOSITY':'error','PYTHONWARNINGS':'ignore'})
    print('FÆRDIG')
