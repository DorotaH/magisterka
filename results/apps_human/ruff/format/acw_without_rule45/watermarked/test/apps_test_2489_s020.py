# D - Not Divisible
import collections

N = int(input())
a = list(map(int, input().split()))
a = sorted(a, reverse=False)

# collections.Counterは存在しない値を指定すると0を返す
cnt = collections.Counter(a)
m = max(a) + 1
for i in a:
    if 2 <= cnt[i]:
        del cnt[i]
    for j in range(i * 2, m, i):
        del cnt[j]
print(len(cnt.keys()))
