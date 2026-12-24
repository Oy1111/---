import os, sys
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1] if len(sys.argv) > 1 else 'work/stills/final'
fs = sorted(os.listdir(D))
SC = [
 ("0:00","GADEN","BEDST' → guldring glimter · SNAK' → spøgelser med talebobler"),
 ("0:03","BAGLOMMEN","VÆRET → lysrute til fødderne · BARS → sider vælter ud"),
 ("0:05","BANEN","HURTIGE → guldstribe i yderbanen · LANGSOMT → stiplet"),
 ("0:08","ÅRTIER","BARNDOM → barnet gløder ('98 → '26)"),
 ("0:10","STOP","TILBAGE → kører lige igennem · STOP' → rødt + punch"),
 ("0:12","TOPPEN","BUNDEN → elevator-stribe · TOP → $ malet med lys"),
 ("0:15","DRYP","DRYP → guld drypper · SPREDT → glimt breder sig"),
 ("0:17","KOPHOLDER","HVÆS → damp-sky · KOPHOLDER → glimt"),
 ("0:20","ORIGAMI","ORIGAMI → lyspen tegner tranen · FOLDET → seddel foldes"),
 ("0:22","IMITERE","LAGDE → lydspor på gulvet · IMITERE → blå kopier"),
 ("0:24","VARM","SPØRGER → cyan ? · VARM → stålulds-kugle"),
 ("0:26","SOLEN","SOLEN → solbuer · SKOLDET → overeksponering"),
 ("0:29","KOBLING","KOBLING → foden træder · FORDOBLING → ×2"),
 ("0:31","HOP IND","BILEN → døren åbner · HOP → 3 eksponeringer"),
 ("0:33","URET","DAGEN → viserne smører rundt (rød)"),
 ("0:34","SHOPPING","SHOPPING → poser + pengeregn"),
 ("0:36","SMÅTING","SMÅTING → prikkerne forsvinder, han står skarp"),
 ("0:37","MÅNE → SOL","DAGEN → 11 måner, den sidste bliver sol"),
 ("0:39","KOBLING ×4","hook 2: rød palet · FORDOBLING → ×4"),
 ("0:41","HOP IND","IND → bilen kører med rød stribe"),
 ("0:42","URET","DAGEN → viserne smører (rød)"),
 ("0:44","SHOPPING","SHOPPING → poser + pengeregn"),
 ("0:46","TAGET","SMÅTING → sidder over byens små lys"),
 ("0:47","VÆK","DAGEN → går væk ind i lysstriberne"),
 ("0:49","OUTRO","SMÅTING med lyspen → MAS → LIKE · FØLG · SKRIV"),
]
cw, ch, cap = 300, 533, 112
cols = 5
rows = (len(SC) + cols - 1) // cols
W = cols * cw + (cols + 1) * 12
H = 150 + rows * (ch + cap + 12) + 12
im = Image.new('RGB', (W, H), (8, 10, 18))
d = ImageDraw.Draw(im)
B = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
R = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
T = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
d.text((14, 22), "MAS – SMÅTING · LANG LUKKETID", font=T, fill=(255, 215, 114))
d.text((14, 82), "Mas står stille og skarp, mens byen suser forbi som lysstriber – han stresser ikke over småting.", font=R, fill=(243, 236, 223))
d.text((14, 108), "Blå = ORD → hændelse   ·   overgange: iris / blitz / hvid brænding ind i hooket", font=R, fill=(127, 216, 255))
def wrap(s, f, w):
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=f) > w: out.append(line); line = word
        else: line = t
    return out + [line]
for i, (tm, name, ev) in enumerate(SC):
    r, c = divmod(i, cols)
    x = 12 + c * (cw + 12); y = 150 + r * (ch + cap + 12)
    a = Image.open(os.path.join(D, fs[2 * i + 1])).resize((cw, ch))
    im.paste(a, (x, y))
    d.text((x + 4, y + ch + 6), f"{i+1:02d}  {tm}  {name}", font=B, fill=(255, 179, 71))
    for j, l in enumerate(wrap(ev, R, cw - 8)[:4]):
        d.text((x + 4, y + ch + 34 + j * 19), l, font=R, fill=(127, 216, 255))
im.save('storyboard.jpg', quality=88)
print(im.size)
