from collections import Counter

input()
ans = []
for i, j in list(Counter(list(map(int, input().split()))).items()):
    if 4 <= j:
        ans.append(i)
    if 2 <= j:
        ans.append(i)
if 2 <= len(ans):
    ans.sort()
    print((ans[-2] * ans[-1]))
else:
    print((0))
