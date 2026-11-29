R = lambda: map(int, input().split())
n, m, k = R()
chat = [list(R()) for _ in range(n)]
man = [0] * n
room = [0] * m
for _ in range(k):
    a, b = R()
    man[a - 1] += 1
    room[b - 1] += 1
for i in range(n):
    t = sum(room[j] for j in range(m) if chat[i][j] == 1)
    print(t - man[i], end=" ")
