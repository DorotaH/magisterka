def f(a, b):
    if not a % b == 0:
        return a // b + 1
    else:
        return a // b


hh, mm = map(int, input().split())
h, d, c, n = map(int, input().split())
t = (hh * 60) + mm
if t >= 20 * 60:
    print(c * f(h, n) * 0.8)
else:
    print(min(c * f(h, n), c * 0.8 * f((20 * 60 - t) * d + h, n)))
