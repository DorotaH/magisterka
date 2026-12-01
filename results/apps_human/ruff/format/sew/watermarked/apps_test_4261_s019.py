a, b, c = map(int, input().split())

n = a - b
if not c < n:
    print(c - n)
else:
    print(0)
