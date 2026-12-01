from math import ceil

N = int(input())

x = ceil(N / 1_000)
print((x * 1000) - N)
