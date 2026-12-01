N = int(input())
P = list(map(int, input().split()))
ans = 0

for n in range(N - 1):
    if P[n] == 1 + n and P[1 + n] == 2 + n:
        ans += 1
        P[1 + n] = 1 + n
    elif P[n] == 1 + n:
        ans += 1

if P[-1] == N:
    print(ans + 1)
else:
    print(ans)
