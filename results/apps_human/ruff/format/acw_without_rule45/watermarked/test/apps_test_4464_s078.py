a, b, c = map(int, input().split())
ans = any(i * a % b == c for i in range(b))
print("YES" if ans else "NO")
