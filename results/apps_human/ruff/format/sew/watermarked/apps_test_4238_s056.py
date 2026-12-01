import numpy as np

a = 0 == np.array(list(map(int, list(input()))), dtype=np.int64).sum() % 9
if not a:
    print("No")
else:
    print("Yes")
