"""kortet over Vestre Fængsel (OpenStreetMap, ODbL), huset og de andre biler (Poly Haven, CC0): python3 data.py -> ROD/kort.png, hus.png, bil1-4.png"""
import os, sys, cv2, math, numpy as np, skia, xml.etree.ElementTree as ET
ROD = os.environ['ROD']; HER = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HER + '/../../.claude/skills/lyrik-videos-dk/template/lys'); from pano import udsnit
def kort(b=1290, h=1000, m=520.):
    R = ET.parse(ROD + '/vestre.osm').getroot(); N = {n.get('id'): (float(n.get('lon')), float(n.get('lat'))) for n in R.iter('node')}; V = []
    for w in R.iter('way'): V.append(([N[q.get('ref')] for q in w.iter('nd') if q.get('ref') in N], {t.get('k'): t.get('v') for t in w.iter('tag')}))
    F = [p for q, t in V if t.get('building') == 'prison' or 'Vestre Fængsel' in t.get('name', '') for p in q]; cx, cy = np.median([p[0] for p in F]), np.median([p[1] for p in F]); s = b / m; k = math.cos(math.radians(cy)) * 111320
    P = lambda q: [(b / 2 + (x - cx) * k * s, h / 2 - (y - cy) * 110574 * s) for x, y in q]; S = skia.Surface(b, h); c = S.getCanvas(); c.clear(skia.Color(38, 43, 52))
    def st(q, luk): p = skia.Path(); p.moveTo(*q[0]); [p.lineTo(*a) for a in q[1:]]; luk and p.close(); return p
    f = lambda *a, st_=0: (lambda p: (p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(st_), p.setStrokeCap(skia.Paint.kRound_Cap), p.setStrokeJoin(skia.Paint.kRound_Join), p)[-1] if st_ else p)(skia.Paint(AntiAlias=True, Color=skia.Color(*a)))
    for q, t in V:
        if t.get('leisure') in ('park', 'pitch', 'garden') or t.get('landuse') in ('cemetery', 'grass', 'allotments', 'recreation_ground') or t.get('natural') == 'wood': len(q) > 2 and c.drawPath(st(P(q), 1), f(36, 58, 50))
    for q, t in V:
        if t.get('amenity') == 'prison': c.drawPath(st(P(q), 1), f(66, 62, 58)); c.drawPath(st(P(q), 1), f(255, 164, 28, 210, st_=5))
    BR = dict(motorway=30, trunk=28, primary=26, secondary=24, tertiary=20, residential=15, unclassified=14, service=8, living_street=12)
    for i in (0, 1):
        for q, t in V:
            if t.get('highway') in BR: w = BR[t['highway']]; c.drawPath(st(P(q), 0), f(24, 27, 33, st_=w + 5) if i == 0 else f(84, 92, 106, st_=w))
            elif t.get('railway') == 'rail' and i: c.drawPath(st(P(q), 0), f(100, 104, 112, st_=3))
    n = 0
    for q, t in V:
        if 'building' in t and len(q) > 2: p = t.get('building') == 'prison' or 'Fængsel' in t.get('name', ''); n += p; c.drawPath(st(P(q), 1), f(214, 206, 190) if p else f(56, 62, 73)); p and c.drawPath(st(P(q), 1), f(120, 112, 98, st_=3))
    S.makeImageSnapshot().save(ROD + '/kort.png', skia.kPNG); print('fængselsbygninger', n)
if __name__ == '__main__':
    kort(); g = lambda n, a, e, f, b, h: udsnit(f'{ROD}/hent/h/{n}.jpg', a, e, f, b, h)
    H = g('stuttgart_suburbs', 74, 7, 40, 1080, 690); cv2.imwrite(ROD + '/hus.png', H)
    for i, q in enumerate((('stuttgart_suburbs', 21, -7, 29), ('parking_garage', 157, -3, 17), ('parking_garage', 263, -3, 20), ('parking_garage', -36, -3, 19))): cv2.imwrite(f'{ROD}/bil{i + 1}.png', g(*q, 480, 320))
    A = [cv2.resize(cv2.imread(ROD + '/kort.png'), (640, 496)), cv2.resize(H, (776, 496))] ; B = [cv2.resize(cv2.imread(f'{ROD}/bil{i}.png'), (354, 236)) for i in (1, 2, 3, 4)]; cv2.imwrite(ROD + '/data.jpg', np.vstack([np.hstack(A), np.hstack(B)]))
