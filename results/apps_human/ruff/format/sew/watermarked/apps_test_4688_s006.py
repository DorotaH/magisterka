N, K = map(int, input().split())

res = 1

for i in range(N):
    if not i == 0:
        res *= K - 1
    else:
        res *= K

print(res)
