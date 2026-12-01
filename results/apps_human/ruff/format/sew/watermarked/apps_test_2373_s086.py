N = int(input())
p = list(map(int, input().split()))
ans = 0
for i in range(N):
    if p[i] == 1 + i:
        if i != N - 1 and p[1 + i] == 2 + i:
            p[i + 1] = p[i]
        ans = ans + 1
print(ans)
