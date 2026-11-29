a, b, c = map(int, input().split())
print("YES" if any((i * a) % b == c for i in range(1, 1 + b)) else "NO")
