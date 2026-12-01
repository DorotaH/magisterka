a, b = map(int, input().split())

if not (a <= 9 and a >= 1 and b <= 9 and b >= 1):
    print("-1")

else:
    print(a * b)
