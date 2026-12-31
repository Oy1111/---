"""python3 samlet.py bid FRA TIL fil.mp4      et stykke af filmen (billednumre)
python3 samlet.py stills mappe t1 t2 ..."""
import sys, os, subprocess, numpy as np, cv2
import film
cv2.setNumThreads(1)
u8 = lambda I: (np.clip(I, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[1] == 'bid':
        a, b, f = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', f + '.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(u8(film.ramme(i / 30)).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.rename(f + '.tmp.mp4', f); print(f, 'færdig', flush=True)
    else:
        for t in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}/s_{float(t):.2f}.png', u8(film.ramme(float(t)))[..., ::-1])
