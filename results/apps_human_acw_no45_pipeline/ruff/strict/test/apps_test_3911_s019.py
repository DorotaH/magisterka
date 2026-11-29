import math

n = int(input())
ans = [1 + x for x in range(n.bit_length(), -1, -1) if (n >> x) & 1]
for x in ans:
    print(x, end=" ")
