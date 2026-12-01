l = list(map(int, input().split()))
a, b = l[0], l[1]
if not (a > 9 or a < 1 or b > 9 or b < 1):
    print(a * b)
else:
    print(-1)
