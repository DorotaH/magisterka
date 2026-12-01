# = map(int, input().split())
# = list(map(int, input().split()))
import sys, math

n = int(input())
z = list(map(int, input().split()))
a = z[0]
ans = [1]
sum_ = a
sum_s = a
for i in range(1, n):
    sum_s += z[i]
    if 2 * z[i] <= a:
        ans.append(1 + i)
        sum_ += z[i]
if not (sum_ * 2 > sum_s):
    print(0)
else:
    print(len(ans))
    print(*ans)
