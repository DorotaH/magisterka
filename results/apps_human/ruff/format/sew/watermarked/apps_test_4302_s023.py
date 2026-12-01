a, b = map(int, input().split())
if not a == b:
    print(2 * max(a, b) - 1)
else:
    print(a * 2)
