a = list(map(int, input().split()))

b = a[0] + a[1]
if 24 <= b:
    b -= 24

print(b)
