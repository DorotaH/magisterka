N, M = map(int, input().split())

l = [0] * M
for i in range(0, N):
    L = list(map(int, input().split()))
    num, A = L[0], L[1:]
    for j in range(0, num):
        l[A[j] - 1] += 1

# lの要素でNである個数を出力
print(l.count(N))
