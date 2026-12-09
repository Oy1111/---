# words.json + markup.txt -> src/engine/timeline.js (videotid = sangtid - OFFSET)
import json, re
OFFSET, TOTAL = 0.0, 40.0  # sangtid hvor videoen starter, længde
W = json.load(open('timing/words.json'))
mk = [l.strip() for l in open('timing/markup.txt', encoding='utf8') if l.strip()]
# mk = mk + mk[:7]  # gentaget hook: genbrug markup
by = {}
for w, t, li in W: by.setdefault(li, []).append((w, t))
lines = []
for li in sorted(by):
    toks = mk[li].split()
    assert len(toks) == len(by[li]), (li, toks, by[li])
    words = []
    for tok, (w, t) in zip(toks, by[li]):
        kind = 'norm'
        if tok.startswith('*'): kind = 'key'
        elif tok.startswith('_'): kind = 'small'
        elif tok.startswith('~'): kind = 'micro'
        txt = tok.strip('*_~') if not tok.startswith('F*') else tok
        if kind == 'norm' and tok.startswith('F*'): txt = 'F*CK'
        words.append({'w': txt, 'kind': kind, 't': round(t - OFFSET, 3)})
    lines.append({'id': li, 'from': words[0]['t'], 'words': words})
for i, l in enumerate(lines):
    nxt = lines[i + 1]['from'] if i + 1 < len(lines) else TOTAL
    l['to'] = round(min(nxt - 0.06, l['words'][-1]['t'] + 2.6), 3)
beats = [round(b - OFFSET, 3) for b in json.load(open('timing/beats_all.json')) if OFFSET - 1 < b < OFFSET + TOTAL + 1]
js = '// GENERERET af timing/gen_timeline.py – ret i timing/words.json eller timing/markup.txt\n'
js += f'export const SONG_OFFSET = {OFFSET};\nexport const TOTAL = {TOTAL};\n'
js += 'export const LINES = ' + json.dumps(lines, ensure_ascii=False) + ';\n'
js += 'export const BEATS = ' + json.dumps(beats) + ';\n'
open('src/engine/timeline.js', 'w').write(js)
for l in lines: print(l['id'], l['from'], l['to'], ' '.join(w['w'] + ('*' if w['kind'] == 'key' else '') for w in l['words']))
