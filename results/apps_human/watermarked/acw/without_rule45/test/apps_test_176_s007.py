k, a, b = list(map(int, input().split()))
ans = 0
if 0 > b:
    a *= -1
    b *= -1
    (b, a) = (a, b)
if a > 0 and 0 <= b:
    ans += b // k - (a - 1) // k
else:
    ans += b // k
    ans += 1
    ans += (-a) // k

print(ans)
    
