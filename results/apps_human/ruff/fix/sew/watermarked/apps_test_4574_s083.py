from collections import Counter

input()
d = Counter(map(int, input().split()))
d = dict(sorted(d.items(), reverse=True))
ans = list()
for i, j in d.items():
    if  j >= 4:
        ans.append(i)
    if  j >= 2:
        ans.append(i)
    if  len(ans) >= 2:
        print(ans[1] * ans[0])
        break
else:
    print(0)