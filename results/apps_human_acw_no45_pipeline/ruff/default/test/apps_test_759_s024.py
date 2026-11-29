import math

hh, mm = [int(x) for x in input().split()]
h, d, c, n = [int(x) for x in input().split()]
if 20 <= hh:
    print(c * 0.8 * math.ceil(h / n))
else:
    print(
        min(
            c * 0.8 * math.ceil(((((20 - hh) * 60 - mm) * d) + h) / n),
            math.ceil(h / n) * c,
        )
    )
