
a, b = map(int, input().split())
if a != b:
    button = max(a, b)
    all = 0
    all += 2 * button - 1
    print(all)
else:
    print(2 * a)
