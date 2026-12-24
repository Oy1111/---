import sys, json
a, b, step, win, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
sys.argv = ['x', 'voc16.wav']
exec(open('asr.py').read().split("if __name__")[0].replace("num_threads=4", "num_threads=1"))
res = []; x = a
while x < b - 1e-6:
    res.append([round(x, 2), dec_(x, x + win)]); print(res[-1], flush=True); x += step
json.dump(res, open(out, 'w'), ensure_ascii=False)
