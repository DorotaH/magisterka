w, a, b = map(int, input().split())
n = max(a, b) - (w + min(a, b))
if n < 0:
    print(0)
else:
    print(n)
