n, m = map(int, input().split())
s = input()
t = input()
ansC = 10**9
ans = []
i = 0
while i < m - n + 1:
    nowc = 0
    now = []
    for j in range(n):
        if t[i + j] == s[j]:
            continue
        nowc = nowc + 1
        now.append(1 + j)
    if nowc < ansC:
        ansC = nowc
        ans = now[:]
    i = i + 1
print(ansC)
print(*ans)
