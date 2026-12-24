# python3 sheet.py MAPPE ud.jpg [kolonner] [bredde]  – kontaktark af png/jpg stills (9:16)
import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/*.png') + glob.glob(sys.argv[1] + '/*.jpg'))
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6
tw = int(sys.argv[4]) if len(sys.argv) > 4 else 300
th = int(tw * 16 / 9)
rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * tw, rows * (th + 22)), '#222'); d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((tw, th)); x, y = (i % cols) * tw, (i // cols) * (th + 22)
    S.paste(im, (x, y)); d.text((x + 4, y + th + 4), f.split('/')[-1][:-4], fill='white')
S.save(sys.argv[2], quality=88); print(len(fs), 'billeder')
