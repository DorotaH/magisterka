N = int(input())
X = list(map(int, input().split()))

m = round(sum(X) / N)

total = sum((m - i) ** 2 for i in X)
print(total)
