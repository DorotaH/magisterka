import math

x = int(input())
a, ama = x // 11, x % 11
if ama == 0:
    print((a * 2))
elif ama <= 6:
    print((1 + a * 2))
else:
    print((2 + a * 2))
