import numpy as np

H, N = map(int, input().split())
A = np.array(list(map(int, input().split())))

if not H <= np.sum(A):
    print("No")
else:
    print("Yes")
