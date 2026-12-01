n = int(input())
d = list(map(int, input().split()))
sm = 0
for i in range(0, len(d) - 1):
    for j in range(1 + i, len(d)):
        sm += d[j] * d[i]
print(sm)
