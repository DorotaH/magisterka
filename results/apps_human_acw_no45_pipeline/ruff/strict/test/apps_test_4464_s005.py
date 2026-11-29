a, b, c = map(int, input().split())
s = next(("YES" for i in [a * j for j in range(1, b)] if i % b == c), "NO")
print(s)
