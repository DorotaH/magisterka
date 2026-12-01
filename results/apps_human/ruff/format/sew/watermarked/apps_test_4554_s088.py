w, a, b = map(int, input().split())
n = max(a, b) - (min(a, b) + w)
if not n < 0:
    print(n)
else:
    print(0)
