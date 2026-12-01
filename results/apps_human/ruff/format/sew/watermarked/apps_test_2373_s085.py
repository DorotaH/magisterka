N = int(input())
P = [int(x) for x in input().split()]

ans = 0
for i in range(N - 1):
    if P[i] == 1 + i:
        temp = P[i]
        P[i] = P[1 + i]
        P[1 + i] = temp
        ans = ans + 1
if N == P[N - 1]:
    ans += 1
print(ans)
