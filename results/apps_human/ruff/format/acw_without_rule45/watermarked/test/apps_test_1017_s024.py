n = int(input())
ans = 2 * (n - 1) // 3 + int(n % 3 == 0) + 1
print(ans)
