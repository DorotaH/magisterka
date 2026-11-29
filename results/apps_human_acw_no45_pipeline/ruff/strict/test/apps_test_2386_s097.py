n = int(input())
a = list(map(int, input().split()))
a = [a[i] - i for i in range(n)]

import numpy as np

a = np.array(a)
x = np.median(a)
r = sum(abs(a[i] - x) for i in range(n))
print(int(r))
