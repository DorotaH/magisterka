import math

arr = list(map(str, input().strip().split(" ")))
n = int(arr[0])
t = int(arr[1])

h, d, c, nn = list(map(int, input().strip().split(" ")))
if 20 <= n:
    price = 0.8 * c * math.ceil(1.0 * h / nn * 1.0)
else:
    hunger = (20 * 60 - 60 * n - t) * d + h
    # print(hunger,(20*60-n*60-t)*d,h,n)
    price = min(
        0.8 * c * math.ceil(1.0 * hunger / nn * 1.0), math.ceil(1.0 * h / nn * 1.0) * c
    )
print(price)
