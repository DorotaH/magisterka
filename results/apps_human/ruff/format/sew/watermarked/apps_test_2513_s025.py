N = int(input())
S = input()
a = ["SS", "SW", "WS", "WW"]

for i in range(0, N):
    for j in range(4):
        a[j] += "SW"[:: -1 if S[i] == "o" else 1][a[j][i + 1] == a[j][i]]

for i in range(0, 4):
    if a[i][N + 1] == a[i][1] and a[i][N] == a[i][0]:
        print(a[i][1 : 1 + N])
        break
else:
    print(-1)
