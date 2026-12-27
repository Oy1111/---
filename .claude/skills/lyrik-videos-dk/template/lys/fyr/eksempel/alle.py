"""prøver alle steder én gang og skriver fejlene, uden at stoppe: python3 alle.py"""
import film, traceback, time
a = 0.
for b, f in film.STED:
    t = (a + b) / 2; s = time.time()
    try: O = f(t); print(f.__name__, round(t, 2), 'ok', round(time.time() - s, 2), 'maks %.1f' % O.max(), 'nan' if (O != O).any() else '')
    except Exception as e: q = traceback.extract_tb(e.__traceback__)[-1]; print(f.__name__, 'FEJL', repr(e)[:160], q.name, q.lineno)
    a = b
try: film.ramme(3.0); film.ramme(6.95); print('ramme ok')
except Exception: traceback.print_exc()
