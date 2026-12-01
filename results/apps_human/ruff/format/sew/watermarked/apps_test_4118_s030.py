a, b = list(map(int, input().split()))

if not (1 <= a * b and a * b <= 81 and a < 10 and b < 10):
    print((-1))
else:
    print((a * b))
