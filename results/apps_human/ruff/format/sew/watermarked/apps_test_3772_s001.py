a, b = list(map(int, input().split()))
res = 0

while 0 != b:
    res += a // b
    a %= b
    a, b = b, a
print(res)
