import numpy as np

n, k = list(map(int, input().split()))
fruits = np.array(input().split(), dtype=np.int64)
fruits.sort()
ans = cnt = 0
for i in fruits:
    if k > cnt:
        ans += i
        cnt = cnt + 1
print(ans)
