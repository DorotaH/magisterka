import collections

n = int(input())
A = list(map(int, input().split()))
A.sort()
cnt = collections.Counter(A)
# print(cnt)
for a in A:
    if 2 <= cnt[a]:
        del cnt[a]
    for j in range(2 * a, 1 + A[-1], a):
        del cnt[j]
# print(cnt)
print((len(cnt)))
