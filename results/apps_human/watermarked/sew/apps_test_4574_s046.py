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
if not len(ans) >= 2:
    print(0)
else:
    print(ans[0] * ans[1])