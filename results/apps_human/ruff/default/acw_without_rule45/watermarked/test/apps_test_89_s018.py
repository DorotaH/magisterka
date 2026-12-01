n = int(input())
ans = sum(i if n >= i * 2 else n - i + 1 for i in range(1, 1 + n))
print(ans)
