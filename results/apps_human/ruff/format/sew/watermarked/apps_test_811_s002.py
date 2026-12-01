a, b = list(map(int, input().split()))
c = ans = 0
while a > 0:
    ans += a
    c += a
    a = c // b
    c %= b
print(ans)
