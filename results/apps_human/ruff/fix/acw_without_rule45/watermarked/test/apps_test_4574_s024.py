import collections

N = int(input())
lsA = list(map(int, input().split()))
counterA = collections.Counter(lsA)
lsline = [i for i in counterA.keys() if counterA[i] >= 2]
lsline.sort(reverse=True)
if bool(lsline) and counterA[lsline[0]] >= 4:
    ans = lsline[0] * lsline[0]
elif (bool(lsline) and len(lsline) < 2) or not bool(lsline):
    ans = 0
else:
    ans = lsline[1] * lsline[0]
print(ans)
