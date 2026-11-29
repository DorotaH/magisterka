N = int(input())
P = list(map(int, input().split()))

t = list()
for i, p in enumerate(P, 0):
    if  (1 + i)==p:
        t.append(i)

ans = 0
checked = [False] * len(t)
for i in range(0, len(t)):
    if  checked[i]:
        continue
    if not (i + 1 < len(t) and t[i] + 1 == t[i + 1]):
        checked[i] = True
    else:
        checked[i] = True
        checked[i + 1] = True
    ans += 1
print(ans)

