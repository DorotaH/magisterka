import numpy as np

A, B, C, D = map(int, input().split())

a, b = [0 for _ in range(100)], [0 for _ in range(100)]

a[A:B] = [1 for _ in range(0, B - A)]
b[C:D] = [1 for _ in range(0, D - C)]

c = np.array(a) * np.array(b)

print(c.sum())
