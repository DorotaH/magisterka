n, m, k = map(int, input().split())
chatkol = []
chatsmembers = [list(map(int, input().split())) for _ in range(n)]
chatkol = [0] * m
chatsents = [0] * n
for _ in range(k):
    a, b = map(int, input().split())
    chatsents[a - 1] += 1
    chatkol[b - 1] += 1
for i in range(n):
    t = sum(chatkol[j] for j in range(m) if chatsmembers[i][j] == 1)
    print(t - chatsents[i], end=" ")
