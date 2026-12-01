a, b, c = map(int, input().split())

result = next(("YES" for i in range(1, b) if i * a % b == c), "NO")
print(result)
