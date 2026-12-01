import collections

N, lsA = int(input()), list(map(int, input().split()))
counterA = collections.Counter(lsA)
lsline = [i for i in counterA.keys() if counterA[i] >= 2]
lsline.sort(reverse=True)
if not bool(lsline):
    ans = 0
else:
    if counterA[lsline[0]] >= 4:
        ans = lsline[0] * lsline[0]
    elif len(lsline) < 2:
        ans = 0
    else:
        ans = lsline[0] * lsline[1]
print(ans)
