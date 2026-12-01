n = int(input())
x = list(map(int, input().split()))
d = float("inf")
for i in range(1 + max(x)):
    c = sum((x[j] - i) ** 2 for j in range(len(x)))
    d = min(c, d)
print(d)
