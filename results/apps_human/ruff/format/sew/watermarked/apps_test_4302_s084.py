a, b = list(map(int, input().split()))
if b < a:
    ans = a + a - 1
elif b > a:
    ans = b + b - 1
else:
    ans = a + b
print(ans)
