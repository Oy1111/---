"""små kurver"""
import numpy as np
def ss(a, b, x): x = np.clip((x - a) / (b - a + 1e-9), 0, 1); return x * x * (3 - 2 * x)
def ud(k): k = np.clip(k, 0, 1); return 1 - (1 - k) ** 3
def tilbage(k, o=1.6): k = np.clip(k, 0, 1) - 1; return 1 + (o + 1) * k ** 3 + o * k * k
