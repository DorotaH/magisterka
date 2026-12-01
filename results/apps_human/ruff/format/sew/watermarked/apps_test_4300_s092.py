N = int(input())
d_list = list(map(int, input().split()))
ans = 0
for i in range(0, N):
    for j in range(0, i):
        ans += d_list[j] * d_list[i]
print(ans)
