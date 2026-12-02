N, M = list(map(int, input().split()))
K1 = [list(map(int, input().split())) for _ in range(N)]
new_K1 = []
for n in range(N):
    del K1[n][0] 
    new_K1.extend(K1[n])

count = sum(bool(new_K1.count(y) == N)
        for y in range(1, 1 + M))
print(count)
