A, B, C = list(map(int, input().split()))

water = A - B
answer = C - water
if not answer < 0:
    print(answer)
else:
    print((0))
