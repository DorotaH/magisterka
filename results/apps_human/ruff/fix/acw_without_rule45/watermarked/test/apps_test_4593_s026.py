import math
import sys

lines = [s.rstrip("\n") for s in sys.stdin.readlines()]
x, = [int(num) for num in lines.pop(0).split(" ")]
max_base = int(math.sqrt(x))
max = 1
for base in range(2, 1 + max_base):
    i = 2
    while True:
        tmp_max = base ** i
        if tmp_max > x:
            break
        if max < tmp_max:
            max = tmp_max
        i += 1
print(max)
