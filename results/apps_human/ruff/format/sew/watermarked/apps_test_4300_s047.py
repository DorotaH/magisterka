N = int(input())
d_list = list(map(int, input().split()))

ans = 0

for i in range(0, N - 1):
    for j in range(1 + i, N):
        ans += d_list[j] * d_list[i]

print(ans)
