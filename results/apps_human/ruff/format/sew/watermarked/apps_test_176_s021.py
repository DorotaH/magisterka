k, a, b = map(int, input().split())
ans = 0
if a < 0 and b <= 0:
    a, b = abs(b), abs(a)
if a > 0 and a % k:
    a = a + k - a % k
    if b >= a:
        ans += 1 + (b - a) // k
elif a >= 0:
    ans += 1 + (b - a) // k
elif a < 0 and abs(a) % k:
    a = abs(a) - abs(a) % k
    ans += 1 + a // k
    ans += b // k
elif a < 0:
    ans += 1 + abs(a) // k
    ans += b // k
print(ans)
