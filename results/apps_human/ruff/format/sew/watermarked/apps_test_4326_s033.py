import math

N = int(input())

answer = math.floor(N / 3)


if not answer >= 1:
    print(0)
else:
    print(answer)
