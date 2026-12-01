import math
import numpy as np

time_list = list()
for i in range(0, 5):
    time_list.append(int(input()))

r_list = list()
for i in time_list:
    r_list.append((i - 1) % 10)

x = np.argmin(r_list)
for i in range(0, 5):
    if x != i:
        time_list[i] = int(10 * math.ceil(time_list[i] * 0.1))
print(sum(time_list, 0))
