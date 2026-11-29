a, b, c = map(int, input().split())

ans = next(("YES" for i in range(1, 1 + b) if i * a % b == c), "NO")
print(ans)
