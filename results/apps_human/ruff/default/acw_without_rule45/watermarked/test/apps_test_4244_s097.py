N = int(input())
X = list(map(int, input().split()))

a = sum(X)
b = sum(num**2 for num in X)
ans = float("inf")
for i in range(1, 101):
    ans = min(ans, i * N * i - 2 * a * i + b)
print(ans)
