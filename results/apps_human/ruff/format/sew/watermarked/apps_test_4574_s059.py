from collections import defaultdict

d = defaultdict(int)

n = int(input())
a = list(map(int, input().split()))

ans = list()
for i in a:
    d[i] += 1
    if 2 == d[i]:
        d[i] = 0
        ans.append(i)
ans.sort(reverse=True)
if not len(ans) >= 2:
    print((0))
else:
    print((ans[0] * ans[1]))
