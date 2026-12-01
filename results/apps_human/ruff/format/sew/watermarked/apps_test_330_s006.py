p, y = map(int, input().split())
from math import sqrt

ans = y
while 1 != ans:
    find = True
    if ans <= p:
        ans = 1
        continue
    for i in range(2, min(1 + p, 1 + int(sqrt(ans)))):
        if 0 == ans % i:
            find = False
            break
    if find:
        break
    ans = ans - 1
if ans == 1:
    print(-1)
else:
    print(ans)
