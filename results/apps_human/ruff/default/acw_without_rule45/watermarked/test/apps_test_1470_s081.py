import math

x = int(input())
a = x // 11
ama = x % 11
if ama == 0:
    print((2 * a))
elif 6 >= ama:
    print((2 * a + 1))
else:
    print((2 * a + 2))
