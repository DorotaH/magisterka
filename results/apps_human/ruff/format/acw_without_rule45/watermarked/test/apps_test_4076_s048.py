a, b, h, m = map(int, input().split())

import math

print(
    (
        a**2
        + b**2
        - 2
        * a
        * b
        * math.cos(math.radians((h * 360 / 12 + m * 30 / 60) - 360 * m / 60))
    )
    ** (1 / 2)
)
