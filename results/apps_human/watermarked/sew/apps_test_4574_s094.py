from collections import Counter

input()
ans = list()
for i, j in list(Counter(list(map(int, input().split()))).items()):
    if  j >= 4:
        ans.append(i)
    if  j >= 2:
        ans.append(i)
if not len(ans) >= 2:
    print((0))
else:
    ans.sort()
    print((ans[-1] * ans[-2]))