n, m = map(int, input().split())
line = [0 for _ in range(1 + m)]
for _ in range(n):
    like_list = list(map(int, input().split()))
    for j in range(like_list[0]):
        line[like_list[1 + j]] += 1
ans = sum(bool(line[i] == n) for i in range(1 + m))
print(ans)
