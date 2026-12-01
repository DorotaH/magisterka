k, a, b = map(int, input().split())
ans = 0
if a < 0 and 0 >= b:
    a, b = abs(b), abs(a)
if a > 0 and a % k:
    a = a + k - a % k
    if a <= b:
        ans += (1 + (b - a) // k)
elif a >= 0:
    ans += (1 + (b - a) // k)
elif abs(a) % k:
    a = abs(a) - abs(a) % k
    ans += (a // k + 1)
    ans += (b // k)
else:
    ans += (abs(a) // k + 1)
    ans += (b // k)
print(ans)
