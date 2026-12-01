n = int(input())
lr = [list(map(int, input().split())) for _ in range(n)]
ans = sum((lr[i][1] - lr[i][0] + 1) for i in range(n))
print(ans)
