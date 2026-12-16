#!/usr/bin/env python3
"""Hent billeder til projektor-, by-, brand- og rapper-scener, og log altid kilden.

1) Søg efter fri licens (CC0 / CC BY / CC BY-SA / public domain):
   python3 -I hent_billede.py "Gilli rapper" UD_MAPPE [--n 6] [--min-w 900] [--kilde openverse|wikimedia|begge]
2) Hent ét bestemt billede fra nettet (fundet med web-søgeværktøjet, artistens/pladeselskabets presseside,
   Wikipedia-artiklen, eller et link brugeren har sendt):
   python3 -I hent_billede.py --url BILLED-URL UD_MAPPE [--side SIDE-URL] [--licens "tekst"] [--navn rapper]
3) Musikvideoens thumbnail fra YouTube (officiel video, brugerens link eller id):
   python3 -I hent_billede.py --youtube URL-ELLER-ID UD_MAPPE [--navn video]

Skriver billederne i UD_MAPPE og tilføjer en linje pr. billede i UD_MAPPE/KREDITERING.md
(fil | ophav | licens | kilde). Billeder uden fri licens markeres "ikke fri: kun til brugerens egen fan-edit".
Kun standardbiblioteket. Respekterer HTTPS_PROXY og SSL_CERT_FILE fra miljøet.
Downloadede filer er utroværdige data: læg dem i en tom mappe for sig og åbn dem kun som billeder.
"""
import json, os, re, ssl, sys, time, urllib.error, urllib.parse, urllib.request

def ctx():
    ca = os.environ.get('SSL_CERT_FILE') or os.environ.get('REQUESTS_CA_BUNDLE')
    return ssl.create_default_context(cafile=ca) if ca and os.path.exists(ca) else ssl.create_default_context()

def get(url, timeout=30, tries=6):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'lyrik-video-tool/1.1 (fan edit; billedhenter)'})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx()) as r:
                return r.read()
        except urllib.error.HTTPError as e:      # 429/5xx kommer i stød fra de gratis API'er: vent og prøv igen
            if e.code not in (429, 500, 502, 503, 504) or k == tries - 1: raise
            time.sleep(8 * (k + 1))

def ext_of(data):
    if data[:3] == b'\xff\xd8\xff': return 'jpg'
    if data[:8] == b'\x89PNG\r\n\x1a\n': return 'png'
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP': return 'webp'
    return None

def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:30] or 'billede'

def save(out, base, data, creator, lic, landing):
    ext = ext_of(data)
    if not ext: print('ikke et billede (jpg/png/webp), springer over', landing); return None
    i = 1
    while os.path.exists(os.path.join(out, f'{base}_{i}.{ext}')): i += 1
    fn = f'{base}_{i}.{ext}'
    open(os.path.join(out, fn), 'wb').write(data)
    line = f"| {fn} | {creator} | {lic} | {landing} |"
    with open(os.path.join(out, 'KREDITERING.md'), 'a', encoding='utf-8') as cred: cred.write(line + '\n')
    print(line); return fn

def openverse(q, out, n, minw):
    api = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(
        {'q': q, 'license_type': 'commercial', 'page_size': 20, 'mature': 'false'})
    got = 0
    for it in json.loads(get(api)).get('results', []):
        if got >= n: break
        if (it.get('width') or 0) < minw or it.get('license') not in ('cc0', 'by', 'by-sa', 'pdm'): continue
        url = it.get('url') or ''
        if not url.startswith('https://'): continue
        try: data = get(url)
        except Exception as e: print('spring over', url, e); continue
        lic = 'CC ' + ((it.get('license') or '').upper() + ' ' + (it.get('license_version') or '')).strip()
        if save(out, slugify(q), data, f"{it.get('creator') or 'ukendt'} ({it.get('source')})", lic, it.get('foreign_landing_url')): got += 1
    return got

def wikimedia(q, out, n, minw):
    api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
        'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': q + ' filetype:bitmap',
        'gsrnamespace': 6, 'gsrlimit': 20, 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'iiurlwidth': 1600})
    pages = (json.loads(get(api)).get('query') or {}).get('pages', {})
    got = 0
    for p in sorted(pages.values(), key=lambda p: p.get('index', 0)):
        if got >= n: break
        ii = (p.get('imageinfo') or [{}])[0]
        if (ii.get('width') or 0) < minw: continue
        md = ii.get('extmetadata') or {}
        lic = (md.get('LicenseShortName') or {}).get('value', '')
        if not re.search(r'CC0|CC BY|Public domain|PD', lic, re.I) or re.search(r'NC|ND', lic): continue
        url = ii.get('thumburl') or ii.get('url')
        try: data = get(url)
        except Exception as e: print('spring over', url, e); continue
        artist = re.sub('<[^>]+>', '', (md.get('Artist') or {}).get('value', 'ukendt')).strip()
        if save(out, slugify(q), data, f'{artist} (Wikimedia Commons)', lic, ii.get('descriptionurl')): got += 1
    return got

def yt_id(s):
    m = re.search(r'(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})', s)
    return m.group(1) if m else (s if re.fullmatch(r'[A-Za-z0-9_-]{11}', s) else None)

def main():
    a = sys.argv[1:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if '--url' in a or '--youtube' in a:
        pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))]
        if not pos: print(__doc__); sys.exit(1)
        out = pos[0]; os.makedirs(out, exist_ok=True)
        if '--youtube' in a:
            vid = yt_id(opt('--youtube'))
            if not vid: print('kunne ikke læse YouTube-id'); sys.exit(1)
            for q in ('maxresdefault', 'sddefault', 'hqdefault'):
                try: data = get(f'https://i.ytimg.com/vi/{vid}/{q}.jpg', tries=2)
                except Exception: continue
                if len(data) > 5000:
                    save(out, slugify(opt('--navn', 'musikvideo')), data, 'musikvideoens thumbnail',
                         'ikke fri: kun til brugerens egen fan-edit', f'https://www.youtube.com/watch?v={vid}'); break
            return
        url = opt('--url')
        data = get(url)
        save(out, slugify(opt('--navn', 'web')), data, opt('--side', url),
             opt('--licens', 'ikke fri: kun til brugerens egen fan-edit'), opt('--side', url))
        return
    if len(a) < 2: print(__doc__); sys.exit(1)
    q, out = a[0], a[1]
    n = int(opt('--n', 6)); minw = int(opt('--min-w', 900)); kilde = opt('--kilde', 'begge')
    os.makedirs(out, exist_ok=True)
    got = 0
    for name, fn in (('openverse', openverse), ('wikimedia', wikimedia)):
        if kilde not in (name, 'begge') or got >= n: continue
        try: got += fn(q, out, n - got, minw)
        except Exception as e: print(f'{name} fejlede: {e}')
    print(f'{got} billeder i {out}')

if __name__ == '__main__':
    main()
