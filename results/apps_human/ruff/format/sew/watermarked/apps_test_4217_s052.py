N, M = map(int, input().split())
food = list()
for i in range(0, N):
    food.append(list(map(int, input().split())))

like = [0 for i in range(0, M)]
for i in range(0, N):
    for j in range(food[i][0]):
        like[food[i][j + 1] - 1] += 1
print(like.count(N))
