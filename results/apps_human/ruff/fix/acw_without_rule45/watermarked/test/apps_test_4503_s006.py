import numpy as np

H, N = map(int, input().split())
A = np.array(list(map(int, input().split())))

if np.sum(A) >= H:
    print('Yes')
else:
    print('No')
