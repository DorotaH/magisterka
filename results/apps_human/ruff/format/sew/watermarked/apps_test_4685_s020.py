X = list(map(int, input().split()))
K = int(input())
X.sort()
for i in range(K):
    X[-1] = 2 * X[-1]
print(sum(X))
