import numpy as np

s = list(map(int, input().split()))

p = np.prod(s)
if not (p % 2 == 0):
    print("Odd")
else:
    print("Even")
