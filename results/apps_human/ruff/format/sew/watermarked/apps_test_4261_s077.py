a, b, c = map(int, input().split(" "))
if not (b + c >= a):
    print(0)
else:
    print(b + c - a)
