N = int(input())
d = list(map(int, input().split()))
kaifuku = 0


for i in range(0, N):
    for j in range(1 + i, N):
        kaifuku += d[j] * d[i]

print(kaifuku)
