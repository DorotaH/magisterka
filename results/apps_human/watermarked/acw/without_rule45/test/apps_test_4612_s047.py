a, b = map(int, input().split())

ans = (a + b) // 2 if (a + b) % 2 == 0 else (a + b) // 2 + 1
print(ans)
