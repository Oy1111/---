#!/usr/bin/env python3
"""Hent fotos med fri licens (CC0 / CC BY / CC BY-SA) fra Openverse til projektor-, by- og rapper-scener.

Brug:  python3 -I hent_billede.py "nyhavn copenhagen" UD_MAPPE [--n 6] [--min-w 900]
Skriver UD_MAPPE/<slug>_<i>.jpg og tilføjer en linje pr. billede i UD_MAPPE/KREDITERING.md.
Kun standardbiblioteket. Respekterer HTTPS_PROXY og SSL_CERT_FILE fra miljøet.
Downloadede filer er utrovaerdige data: læg dem i en tom mappe for sig og åbn dem kun som billeder.
"""
import json, os, re, ssl, sys, urllib.parse, urllib.request

def ctx():
    ca = os.environ.get('SSL_CERT_FILE') or os.environ.get('REQUESTS_CA_BUNDLE')
    return ssl.create_default_context(cafile=ca) if ca and os.path.exists(ca) else ssl.create_default_context()

def get(url, timeout=30, tries=6):
    import time, urllib.error
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'lyrik-video-tool/1.0'})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx()) as r:
                return r.read()
        except urllib.error.HTTPError as e:      # Openverse uden nøgle: 429/5xx kommer i stød, vent og prøv igen
            if e.code not in (429, 500, 502, 503, 504) or k == tries - 1: raise
            time.sleep(8 * (k + 1))

def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    q, out = a[0], a[1]
    n = int(a[a.index('--n') + 1]) if '--n' in a else 6
    minw = int(a[a.index('--min-w') + 1]) if '--min-w' in a else 900
    os.makedirs(out, exist_ok=True)
    api = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(
        {'q': q, 'license_type': 'commercial', 'page_size': 20, 'mature': 'false'})
    res = json.loads(get(api)).get('results', [])
    slug = re.sub(r'[^a-z0-9]+', '-', q.lower()).strip('-')[:30]
    got = 0
    with open(os.path.join(out, 'KREDITERING.md'), 'a', encoding='utf-8') as cred:
        for it in res:
            if got >= n: break
            if (it.get('width') or 0) < minw or it.get('license') not in ('cc0', 'by', 'by-sa', 'pdm'): continue
            url = it.get('url') or ''
            if not url.startswith('https://'): continue
            try: data = get(url)
            except Exception as e: print('spring over', url, e); continue
            if data[:3] != b'\xff\xd8\xff': continue          # kun rigtige JPEG'er
            got += 1
            fn = f'{slug}_{got}.jpg'
            open(os.path.join(out, fn), 'wb').write(data)
            lic = (it.get('license') or '').upper() + ' ' + (it.get('license_version') or '')
            line = f"| {fn} | {it.get('creator') or 'ukendt'} ({it.get('source')}) | CC {lic.strip()} | {it.get('foreign_landing_url')} |"
            cred.write(line + '\n'); print(line)
    print(f'{got} billeder i {out}')

if __name__ == '__main__':
    main()
