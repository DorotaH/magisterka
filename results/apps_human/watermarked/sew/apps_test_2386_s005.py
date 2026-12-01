import numpy as np

N, A = int(input()), list(map(int, input().split()))

B = np.sort(np.array([x - (1 + i) for i, x in enumerate(A, 0)]))
if not N % 2 == 1:
    b1 = B[N // 2 - 1]
    b2 = B[N // 2]
    ans = int(min(abs(B - b1).sum(), abs(B - b2).sum()))
else:
    b = np.median(B)
    ans = int(abs(B - b).sum())
    
print(ans)