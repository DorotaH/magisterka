a, b = map(int, input().split())
if not a != b:
    print(a * 2)
else:
    button = max(a, b)
    all = 0
    all += button * 2 - 1
    print(all)
