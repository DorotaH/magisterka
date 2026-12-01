N = int(input())
d_list = list(map(int, input().split()))

ans = 0

for i in range(N - 1):
    for j in range(i + 1, N):
        ans += d_list[j] * d_list[i]

print(ans)
