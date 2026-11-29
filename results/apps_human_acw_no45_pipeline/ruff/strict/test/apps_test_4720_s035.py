N = int(input())
lr = [list(map(int, input().split())) for _ in range(N)]
ans = sum(i[1] - i[0] + 1 for i in lr)
print(ans)
