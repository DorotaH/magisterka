import math

arr = list(map(str, input().strip().split(" ")))
n, t = int(arr[0]), int(arr[1])

h, d, c, nn = list(map(int, input().strip().split(" ")))
if not (n >= 20):
    hunger = (20 * 60 - n * 60 - t) * d + h
    # print(hunger,(20*60-n*60-t)*d,h,n)
    price = min(
        0.8 * c * math.ceil(hunger * 1.0 / nn * 1.0), math.ceil(h * 1.0 / nn * 1.0) * c
    )
    print(price)
else:
    price = 0.8 * c * math.ceil(h * 1.0 / nn * 1.0)
    print(price)
