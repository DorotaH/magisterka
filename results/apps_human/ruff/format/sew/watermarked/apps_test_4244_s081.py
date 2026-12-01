N, X = int(input()), list(map(int, input().split()))

D = [(x - round(sum(X) / N)) ** 2 for x in X]

print(sum(D, 0))
