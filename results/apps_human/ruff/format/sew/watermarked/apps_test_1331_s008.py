n, m, k = list(map(int, input().split()))
a = list(map(int, input().split()))
a.sort()
from collections import deque

d = deque([])
ans = 0
for i in a:
    if len(d) > 0 and d[0] < i - m + 1:
        d.popleft()
    if not len(d) < k - 1:
        ans += 1
    else:
        d.append(i)
print(ans)
