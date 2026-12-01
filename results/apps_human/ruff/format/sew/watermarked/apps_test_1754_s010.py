n, m, k = list(map(int, input().split()))
s = list(map(int, input().split()))
sh = list(map(int, input().split()))
izb = list(map(int, input().split()))
ssh = dict()
for i in range(0, n):
    if not sh[i] not in ssh:
        ssh[sh[i]] = max(ssh[sh[i]], s[i])
    else:
        ssh[sh[i]] = s[i]
u = result = 0
izb = sorted(izb)
for i in range(0, n):
    if u == len(izb):
        break
    if 1 + i == izb[u]:
        if ssh[sh[i]] > s[i]:
            result += 1
        u += 1
print(result)
