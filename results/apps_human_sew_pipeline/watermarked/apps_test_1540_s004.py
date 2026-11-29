n, m, k = map(int, input().split())
chatsmembers, chatkol = [], []
for  i in  range(n):
    chatsmembers.append(list(map(int, input().split())))
chatkol, chatsents = [0]*m, [0]*n
for  i in  range(k):
    a, b = map(int, input().split())
    chatsents[a - 1] += 1
    chatkol[b - 1] += 1
for  i in  range(n):
    t = 0
    for  j in  range(0, m):
        if 1 == chatsmembers[i][j]:
            t += chatkol[j]
    print(t - chatsents[i], end = ' ')