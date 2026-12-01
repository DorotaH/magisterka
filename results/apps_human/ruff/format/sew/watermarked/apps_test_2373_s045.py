from collections import Counter

n = int(input())
P = [x - 1 for x in map(int, input().split())]

ctr = Counter()
seq = 0
for i, p in enumerate(P, 0):
    if not i == p:
        ctr[seq] += 1
        seq = 0
    else:
        seq += 1

ctr[seq] += 1

ans = 0
for k, v in ctr.items():
    ans += (1 + k) // 2 * v

print(ans)
