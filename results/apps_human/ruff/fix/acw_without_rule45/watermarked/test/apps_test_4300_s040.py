import itertools

N = int(input())
D = list(map(int, input().split()))

takocombi = list(itertools.combinations(list(range(N)), 2))

ans = sum(D[takocombi[h][1]] * D[takocombi[h][0]] for h in range(len(takocombi)))
print(ans)
