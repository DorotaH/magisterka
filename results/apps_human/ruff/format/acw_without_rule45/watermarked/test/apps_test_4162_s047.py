import math

N = int(input())
List = list(map(int, input().split()))
mid = List[0]
for i in range(1, N):
    mid = List[i] * mid // math.gcd(mid, List[i])
res = sum((mid - 1) % List[i] for i in range(N))
print(res)
