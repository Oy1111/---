import torch, torchaudio, json, re, soundfile as sf, numpy as np
bundle = torchaudio.pipelines.MMS_FA
model = bundle.get_model(with_star=True); model.eval()
tok = bundle.get_tokenizer(); aligner = bundle.get_aligner()
a, sr = sf.read('a16.wav', dtype='float32')
LINES = [l.strip() for l in open('lyr.txt', encoding='utf8') if l.strip()]
def norm(w):
    w = w.lower().replace('16', 'seksten').replace('æ', 'ae').replace('ø', 'o').replace('å', 'aa').replace('*', 'i')
    return re.sub(r"[^a-z]", '', w)
SECTIONS = [(15.9, 48.7, 0, 16), (48.6, 57.1, 16, 20), (56.9, 65.0, 20, 24), (64.8, 66.6, 24, 25)]
out = []
for s0, s1, l0, l1 in SECTIONS:
    seg = torch.tensor(a[int(s0 * sr):int(s1 * sr)]).unsqueeze(0)
    with torch.inference_mode():
        em, _ = model(seg)
    words = []; owner = []
    for li in range(l0, l1):
        for w in LINES[li].split():
            n = norm(w)
            if n: words.append(n); owner.append((li, w))
        words.append('*'); owner.append(None)
    words = ['*'] + words; owner = [None] + owner
    spans = aligner(em[0], tok(words))
    ratio = seg.size(1) / em.size(1) / sr
    for sp, ow in zip(spans, owner):
        if ow is None: continue
        out.append([ow[0], ow[1], round(s0 + sp[0].start * ratio, 3), round(s0 + sp[-1].end * ratio, 3), round(float(np.mean([x.score for x in sp])), 2)])
json.dump(out, open('fa.json', 'w'), ensure_ascii=False)
cur = -1
for li, w, st, en, sc in out:
    if li != cur: print(); print(li, end=': '); cur = li
    print(f'{w}@{st:.2f}({sc})', end=' ')
print()
