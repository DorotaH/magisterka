a, b = map(int, input().split())
if not max(a, b) > min(a, b):
    print(2 * a)
else:
    print(2 * max(a, b) - 1)
