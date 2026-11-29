N, M = map(int, input().split())
foods = [0] * M

for _ in range(N):
    KA = list(map(int, input().split()))

    for a in KA[1:]:
        foods[a - 1] += 1

cnt = sum(bool(j == N) for j in foods)
print(cnt)
