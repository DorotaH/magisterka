n = int (input())
a = list(map(int, input().split()))
a.sort()
b = [0] * (n // 2)
b[0] = 2
for i in range(1, n // 2):
    b[i] = 2 + b[i - 1]
cnt = sum(abs(a[i] - b[i]) for i in range(n // 2))
c = sum(abs(a[i] - (b[i] - 1)) for i in range(n // 2))
print(min(c, cnt))
