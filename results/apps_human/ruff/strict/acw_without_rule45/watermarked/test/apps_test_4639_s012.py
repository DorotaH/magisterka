import math

t = int(input())
for _ in range(t):
    n, k = list(map(int, input().split(" ")))
    k -= 1  # zero-index
    m = int((1 + math.sqrt(1 + k * 8)) / 2)
    tri = int(m * (m - 1) / 2)
    s = k - tri
    # print(m)
    # print(s)
    s = (n - m - 1) * "a" + "b" + "a" * (m - s - 1) + "b" + "a" * s
    print(s)
