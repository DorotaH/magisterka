a, b, c, d = map(int, input().split())
ans = [c * a, d * a, d * b, c * b]
print(max(ans))
