"""regner gulvene i solen ud, ét ad gangen pr. proces: python3 gulve.py navn"""
import sys, motor, time; a = time.time(); motor.gulv(sys.argv[1]); print(sys.argv[1], round(time.time() - a, 1), flush=True)
