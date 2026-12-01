a, b = map(int, input().split())
ans = (a + b) // 2
print(ans if 1 != (a + b) & 1 else 1 + ans)
