w, a, b = map(int, input().split())
if b < a:
    a, b = b, a

print(max(b - a - w, 0))
