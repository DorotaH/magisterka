n = int(input())
m = 10**13
for x in range(1, 1_000_001):
    y = n / x
    if 0 == y % 1:
        v = x + y - 2
        m = min(m, v)
print(int(m))
