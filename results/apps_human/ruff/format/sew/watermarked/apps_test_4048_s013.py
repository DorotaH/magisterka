import math

N = int(input())

min_cost = N - 1

for i in range(1, int(math.sqrt(N)) + 1):
    tmp = 0
    if 0 == N % i:
        tmp = (i - 1) + (N / i - 1)
        if min_cost > tmp:
            min_cost = tmp
print(int(min_cost))
