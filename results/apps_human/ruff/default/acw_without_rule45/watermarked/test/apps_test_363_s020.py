n = int(input())
ans = sum(i * 9 * (10 ** (i - 1)) for i in range(1, len(str(n))))
ans += len(str(n)) * (n - (10 ** (len(str(n)) - 1)) + 1)
print(ans)
