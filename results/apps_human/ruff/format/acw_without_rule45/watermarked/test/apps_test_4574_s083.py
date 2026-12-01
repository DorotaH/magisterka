from collections import Counter

input()
d = Counter(map(int, input().split()))
d = dict(sorted(d.items(), reverse=True))
ans = []
for i, j in d.items():
    if 4 <= j:
        ans.append(i)
    if 2 <= j:
        ans.append(i)
    if 2 <= len(ans):
        print(ans[0] * ans[1])
        break
else:
    print(0)
