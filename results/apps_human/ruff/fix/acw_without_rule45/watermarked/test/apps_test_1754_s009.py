n, m, k = map(int, input().split())
sila = list(map(int, input().split()))
uch = list(map(lambda x: int(x) - 1, input().split()))
maxses = [0 for _ in range(m)]
for i in range(n):
    maxses[uch[i]] = max(maxses[uch[i]], sila[i])
c = list(map(lambda x: int(x) - 1, input().split()))
ans = sum(bool(sila[i] < maxses[uch[i]])
      for i in c)
print(ans)
