l = [int(input()) for _ in range(5)]
from operator import itemgetter

for i in range(5):
    l[i] += 9
    l[i] = str(l[i])
l.sort(key=itemgetter(-1), reverse=True)
for i in range(5):
    l[i] = int(l[i])
    l[i] -= 9
ans = sum(
    (l[i] if l[i] % 10 != 0 and i == 4 or l[i] % 10 == 0 else 10 + l[i] - l[i] % 10)
    for i in range(5)
)
print(ans)
