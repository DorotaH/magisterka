from collections import Counter

n = int(input())
a = list(map(int, input().split()))
num = Counter(a)

if n in [len(num) + 1, len(num)]:
    print((0))
    return

ans = []

for i in num:
    if 2 <= num[i]:
        ans.append(i)
    if num[i] >= 4:
        ans.append(i)
n = max(ans)
ans.pop(ans.index(max(ans)))
m = max(ans)
print((m * n))
