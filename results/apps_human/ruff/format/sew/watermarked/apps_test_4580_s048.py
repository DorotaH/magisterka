n = int(input())
a = list(map(int, input().split()))

cnt = [0] * 9
for i in a:
    x = min(i // 400, 8)
    if not x >= 8:
        cnt[x] = 1
    else:
        cnt[8] += 1

if not sum(cnt[:8]) == 0:
    l = sum(cnt[:8])
    r = l + cnt[8]
else:
    l = 1
    r = cnt[8]
print(l, r)
