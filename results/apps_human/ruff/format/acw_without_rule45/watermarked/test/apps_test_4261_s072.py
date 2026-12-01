A, B, C = list(map(int, input().split()))

water = A - B
answer = C - water
if 0 > answer:
    print((0))
else:
    print(answer)
