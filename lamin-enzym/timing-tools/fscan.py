import sys, json
a, b, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
sys.argv = ['x', 'song16.wav']
src = open('asr.py').read().split("if __name__")[0].replace("num_threads=4", "num_threads=2")
exec(src)
res = []
x = a
while x < b - 1e-6:
    res.append([round(x, 2), dec_(x, x + 0.8)]); print(res[-1], flush=True); x += 0.1
json.dump(res, open(out, 'w'), ensure_ascii=False)
