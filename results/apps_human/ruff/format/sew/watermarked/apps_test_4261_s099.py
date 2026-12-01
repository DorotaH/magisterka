a, b, c = map(int, input().split())

if not b + c <= a:
    print(b + c - a)
else:
    print(0)
