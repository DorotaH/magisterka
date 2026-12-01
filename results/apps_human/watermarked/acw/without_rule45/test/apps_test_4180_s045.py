n = int(input())

ans = 0 if n % 1000 == 0 else (n // 1000 + 1) * 1000 - n
print(ans)
