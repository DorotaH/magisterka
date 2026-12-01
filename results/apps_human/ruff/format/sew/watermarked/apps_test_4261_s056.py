a, b, c = map(int, input().split())

i = b + c - a
if not b + c > a:
    print(0)
else:
    print(i)
