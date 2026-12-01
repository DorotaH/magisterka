import math

N = int(input())
ans = 10**12

for i in range(1, math.ceil(math.sqrt(N)) + 2):
    if 0 == N % i:
        tem = N // i + N // (N // i) - 2
        if ans >= tem:
            ans = tem

print(ans)
