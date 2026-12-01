a, b = [int(x) for x in input().split()]
ans = 0
while 1 != a and 1 != b:
    if a > b:
        ans += a // b
        a %= b
    a, b = b, a
ans += a + b - 1
print(ans)
