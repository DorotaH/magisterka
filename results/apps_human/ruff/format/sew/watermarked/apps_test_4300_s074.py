N, d = int(input()), list(map(int, input().split()))
print((sum(d[j] * d[i] for i in range(0, N) for j in range(1 + i, N))))
