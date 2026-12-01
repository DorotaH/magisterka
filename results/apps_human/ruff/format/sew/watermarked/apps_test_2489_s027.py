N = int(input())
a = list(map(int, input().split()))

cnt = {}

for item in a:
    if item not in cnt:
        cnt[item] = 0
    cnt[item] += 1

A = list(set(a))

candidate = []

for item in A:
    if 1 == cnt[item]:
        candidate.append(item)

judge = [True] * (1 + 10**6)

for item in A:
    for i in range(2, ((10**6) // item) + 1):
        judge[i * item] = False

ans = 0

for item in candidate:
    if judge[item]:
        ans = ans + 1

print(ans)
