import numpy as np

x, y = np.array(list(map(int, input().split()))), np.arange(1, 6)
print(-sum(x - y, 0))
