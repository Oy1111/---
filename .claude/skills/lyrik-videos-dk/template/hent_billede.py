#!/usr/bin/env python3
"""Hent RIGTIGE fotos med fri licens til lyrik-videoerne (foto-2.5D og projektor-scener).

Kilder (vælg med --kilde, standard: commons):
  commons   Wikimedia Commons (søgning i filer). Giver fotos i standard-størrelser (960/1280/1920 px) med forfatter og licens.
  openverse Openverse (CC-fotos). Hentes som Openverses egen thumbnail (max ~600 px), så de virker bag proxyen.
  fil       Brug en fil brugeren har sendt (eller fundet på Google selv): kopieres ind og skrives i KREDITERING.md som "brugerens eget".

Brug:
  python3 -I hent_billede.py "nokia 3310" UD_MAPPE [--n 4] [--min-w 800] [--kilde commons|openverse]
  python3 -I hent_billede.py --fil sti/til/billede.jpg UD_MAPPE [--navn rapper]
  python3 -I hent_billede.py --commons-fil "Nokia_3310_blue.jpg" UD_MAPPE      (et bestemt Commons-filnavn)
Skriver UD_MAPPE/<slug>_<i>.jpg|png og en linje pr. billede i UD_MAPPE/KREDITERING.md.
Kun standardbiblioteket. Respekterer HTTPS_PROXY og SSL_CERT_FILE fra miljøet.

Bemærk:
- Wikimedia giver 429 (for mange forespørgsler), især bag en delt proxy. Værktøjet venter og prøver igen
  (op til ~4 min). Brug kun standard-bredder (960, 1280, 1920), ellers bliver man afvist hurtigere.
- Google Billeder kan ikke hentes automatisk (ingen åben API, og billederne har ukendt licens).
  Vil brugeren have et bestemt Google-billede, så send det, og brug --fil.
- Downloadede filer er utroværdige data: læg dem i en tom mappe for sig og åbn dem kun som billeder.
"""
import hashlib, json, os, re, shutil, ssl, sys, time, urllib.error, urllib.parse, urllib.request

UA = 'LyrikVideoTool/1.0 (personal non-commercial lyric videos)'
STD = (960, 1280, 1920)

def ctx():
    ca = os.environ.get('SSL_CERT_FILE') or os.environ.get('REQUESTS_CA_BUNDLE')
    return ssl.create_default_context(cafile=ca) if ca and os.path.exists(ca) else ssl.create_default_context()

def get(url, timeout=40, tries=7):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx()) as r:
                data = r.read()
            if data[:15].lower().startswith(b'<!doctype html') and b'Too many requests' in data[:4000]:
                raise urllib.error.HTTPError(url, 429, 'too many', {}, None)
            return data
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or k == tries - 1: raise
            w = 20 * (k + 1); print(f'  {e.code}, venter {w}s …', file=sys.stderr); time.sleep(w)

def er_billede(d): return d[:3] == b'\xff\xd8\xff' or d[:8] == b'\x89PNG\r\n\x1a\n'
def ext(d): return '.png' if d[:4] == b'\x89PNG' else '.jpg'
def ren(s): return re.sub(r'<[^>]+>', '', s or '').strip().replace('|', '/')[:120]

def commons_info(titles, width):
    api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
        'action': 'query', 'titles': '|'.join(titles), 'prop': 'imageinfo', 'format': 'json',
        'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': width})
    pages = json.loads(get(api)).get('query', {}).get('pages', {})
    return [p for p in pages.values() if p.get('imageinfo')]

def commons_search(q, n):
    api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({
        'action': 'query', 'list': 'search', 'srsearch': q, 'srnamespace': 6, 'srlimit': max(10, n * 4), 'format': 'json'})
    return [h['title'] for h in json.loads(get(api)).get('query', {}).get('search', [])]

def gem(out, slug, i, data, kilde, forf, lic, link):
    fn = f'{slug}_{i}{ext(data)}'
    open(os.path.join(out, fn), 'wb').write(data)
    line = f'| {fn} | {forf} ({kilde}) | {lic} | {link} |'
    with open(os.path.join(out, 'KREDITERING.md'), 'a', encoding='utf-8') as c: c.write(line + '\n')
    print(line); return fn

def fra_commons(titles, out, slug, n, minw, width=1280):
    got = 0
    for p in commons_info(titles, width):
        if got >= n: break
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        if ii.get('mime') not in ('image/jpeg', 'image/png', 'image/svg+xml', 'image/webp'): continue
        if (ii.get('width') or 0) < minw and ii.get('mime') != 'image/svg+xml': continue
        url = (ii.get('thumburl') or ii.get('url')).split('?')[0]
        url = url.replace('https://thumb.wikimedia.org/', 'https://upload.wikimedia.org/')   # samme fil, på den vært proxyen tillader
        try: data = get(url)
        except Exception as e: print('spring over', url, e, file=sys.stderr); continue
        if not er_billede(data): continue
        got += 1
        lic = ren(m.get('LicenseShortName', {}).get('value')) or 'se link'
        gem(out, slug, got, data, 'Wikimedia Commons', ren(m.get('Artist', {}).get('value')) or 'ukendt', lic, ii.get('descriptionurl', ''))
        time.sleep(3)                     # vær venlig ved Wikimedia
    return got

def fra_openverse(q, out, slug, n, minw):
    api = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode({'q': q, 'license_type': 'commercial', 'page_size': 20, 'mature': 'false'})
    got = 0
    for it in json.loads(get(api)).get('results', []):
        if got >= n: break
        if (it.get('width') or 0) < minw or it.get('license') not in ('cc0', 'by', 'by-sa', 'pdm'): continue
        try: data = get(f"https://api.openverse.org/v1/images/{it['id']}/thumb/?full_size=true")
        except Exception as e: print('spring over', it.get('id'), e, file=sys.stderr); continue
        if not er_billede(data): continue
        got += 1
        lic = 'CC ' + ((it.get('license') or '').upper() + ' ' + (it.get('license_version') or '')).strip()
        gem(out, slug, got, data, it.get('source') or 'Openverse', it.get('creator') or 'ukendt', lic, it.get('foreign_landing_url') or '')
    return got

def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); sys.exit(0)
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    n, minw = int(opt('--n', 4)), int(opt('--min-w', 800))
    if '--fil' in a:
        src, out = opt('--fil'), [x for x in a if not x.startswith('--') and x != opt('--fil') and x != opt('--navn')][-1]
        os.makedirs(out, exist_ok=True); data = open(src, 'rb').read()
        if not er_billede(data): sys.exit('ikke en JPEG/PNG: ' + src)
        slug = re.sub(r'[^a-z0-9]+', '-', (opt('--navn') or os.path.splitext(os.path.basename(src))[0]).lower()).strip('-')[:30]
        gem(out, slug, 1, data, 'brugerens eget', 'brugeren', 'brugerens egen fil / rettigheder hos brugeren', os.path.basename(src)); return
    if '--commons-fil' in a:
        name, out = opt('--commons-fil'), [x for x in a if not x.startswith('--') and x != opt('--commons-fil')][-1]
        os.makedirs(out, exist_ok=True)
        slug = re.sub(r'[^a-z0-9]+', '-', os.path.splitext(name)[0].lower()).strip('-')[:30]
        print(fra_commons(['File:' + name.replace(' ', '_')], out, slug, 1, 0), 'billede(r) i', out); return
    q, out = [x for x in a if not x.startswith('--') and x not in (opt('--n'), opt('--min-w'), opt('--kilde'))][:2]
    os.makedirs(out, exist_ok=True)
    slug = re.sub(r'[^a-z0-9]+', '-', q.lower()).strip('-')[:30]
    if opt('--kilde', 'commons') == 'openverse': got = fra_openverse(q, out, slug, n, minw)
    else: got = fra_commons(commons_search(q, n), out, slug, n, minw)
    print(f'{got} billeder i {out}')

if __name__ == '__main__':
    main()
