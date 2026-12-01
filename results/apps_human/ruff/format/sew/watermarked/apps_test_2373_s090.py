N = int(input())
P = list(map(int, input().split()))
for i in range(0, N):
    if not P[i] == i + 1:
        P[i] = False
    else:
        P[i] = True
ans = 0
for i in range(0, N):
    if P[i]:
        ans += 1
        if 1 + i < N and P[1 + i]:
            P[1 + i] = False
print(ans)
