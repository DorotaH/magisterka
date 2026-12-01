n, k = map(int, input().split())
if not n >= 10:
    print(k + (10 - n) * 100)
else:
    print(k)
