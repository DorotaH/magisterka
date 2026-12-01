p, y = map(int, input().split())
from math import sqrt

ans = y
while ans != 1:
    if ans <= p:
        ans = 1
        continue
    find = all(ans % i != 0 for i in range(2, min(1 + p, int(sqrt(ans)) + 1)))
    if find:
        break
    ans -= 1
if ans == 1:
    print(-1)
else:
    print(ans)
