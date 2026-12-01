N, X = int(input()), list(map(int, input().split()))

P = int(0.5 + sum(X) / N)
print(sum((x - P) ** 2 for x in X))
