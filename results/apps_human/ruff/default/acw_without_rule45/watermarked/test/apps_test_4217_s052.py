N, M = map(int, input().split())
food = [list(map(int, input().split())) for _ in range(N)]
like = [0 for _ in range(M)]
for i in range(N):
    for j in range(food[i][0]):
        like[food[i][1 + j] - 1] += 1
print(like.count(N))
