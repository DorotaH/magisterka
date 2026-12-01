X = int(input())

ans = 1
for i in range(2, 1 + X):
    t = i * i
    while t <= X:
        ans = max(ans, t)
        t *= i

print(ans)
