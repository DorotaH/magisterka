N, X = int(input()), list(map(int, input().split()))
print(min(sum((X[j] - i) ** 2 for j in range(0, N)) for i in range(min(X), 1 + max(X))))
