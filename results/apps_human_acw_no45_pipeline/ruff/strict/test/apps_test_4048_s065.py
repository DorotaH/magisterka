import math

N = int(input())
ans = 10**12

for i in range(1, 2 + math.ceil(math.sqrt(N))):
    if N % i == 0:
        tem = N // i + N // (N // i) - 2
        if ans >= tem:
            ans = tem

print(ans)
