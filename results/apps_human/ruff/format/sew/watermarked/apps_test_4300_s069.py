N, D = int(input()), list(map(int, input().split()))
print(sum([D[i] * D[j] for i in range(N) for j in range(i + 1, N)], 0))
