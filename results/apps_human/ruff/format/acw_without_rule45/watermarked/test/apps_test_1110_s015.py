n = int(input())
ans = n + sum(i * (n - i) for i in range(1, 1 + n))
print(ans)
