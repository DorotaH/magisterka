a, b, c = map(int, input().split())
res = next(("YES" for i in range(b) if (i * a) % b == c), "NO")
print(res)
