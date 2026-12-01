import collections

n = int(input())
a = sorted([int(i) for i in input().split()])
cnt = collections.Counter(a)
max_i = 1 + a[-1]
for i in a:
    if 2 <= cnt[i]:
        del cnt[i]
    for j in range(i * 2, max_i, i):
        del cnt[j]
print(len(cnt))
