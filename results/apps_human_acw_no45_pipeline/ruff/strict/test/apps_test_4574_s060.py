from collections import Counter

N = int(input())
A = Counter(list(map(int, input().split())))
B = dict(sorted(list(A.items()), reverse=True))
ans = []
for i, j in list(B.items()):
    if 4 <= j:
        ans.extend((i, i))
    if 2 <= j:
        ans.append(i)
if 2 <= len(ans):
    print((ans[0] * ans[1]))
else:
    print((0))
