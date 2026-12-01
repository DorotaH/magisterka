from math import sqrt

n, k = map(int, input().split())

x = float("inf")

max_div = int(sqrt(n))
for div in range(1, max_div + 1):
    if 0 == n % div:
        div2 = n // div
        if k > div2:
            x = min(x, (div * k) + div2)
        if k > div:
            x = min(x, (div2 * k) + div)
print(x)
