import math
import numpy as np

time_list = [int(input()) for _ in range(5)]
r_list = [(i - 1) % 10 for i in time_list]
x = np.argmin(r_list)
for i in range(5):
    if i != x:
        time_list[i] = int(math.ceil(time_list[i] * 0.1) * 10)
print(sum(time_list))
