n = int(input())
p = list(map(int, input().split()))
cnt = 0
for i in range(n):
    if 1 + i == p[i]:
        if i < n - 1:
            p[i + 1] = p[i]
        cnt = cnt + 1

print(cnt)
