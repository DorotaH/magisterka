k, a, b = list(map(int, input().split()))

if a < 0 and 0 < b:
    print(-a // k + b // k + 1)
elif a > 0 and 0 < b:
    print(b // k - (a - 1) // k)
elif a < 0 and 0 > b:
    print(-a // k - (-b - 1) // k)
elif a < 0 and b == 0:
    print(-a // k + 1)
elif 0 < b and a == 0:
    print(b // k + 1)
else:
    print(1)
