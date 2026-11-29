W, a, b = map(int, input().split())
if (
    a > b
    and a <= W + b
    or a <= b
    and a < b
    and b <= W + a
    or a <= b
    and a >= b
):
    print('0')
elif a > b:
    print(a - b - W)
else:
    print(b - a - W)
