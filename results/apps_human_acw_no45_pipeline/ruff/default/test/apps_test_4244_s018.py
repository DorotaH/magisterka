import math

N = int(input())
lst = list(map(int, input().split()))
X = math.floor(0.5 + sum(lst) / N)
ans = 0
for i in lst:
    ans = (X - i) ** 2 + ans

print(ans)
