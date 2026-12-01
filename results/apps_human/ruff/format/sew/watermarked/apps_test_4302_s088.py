a, b = map(int, input().split())
if not a == b:
    print(max(a, b) * 2 - 1)
else:
    print(a * 2)
