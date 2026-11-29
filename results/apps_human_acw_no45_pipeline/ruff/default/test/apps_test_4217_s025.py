N, M = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(N)]
l = [0] * M
for i in range(N):
    num = A[i][0]
    for j in range(num):
        l[A[i][1 + j] - 1] += 1

# lの要素でNである個数を出力
print(l.count(N))
