W, a, b = map(int, input().split())
ans = 0
if W + a < b:
    ans = b - (W + a)
elif W + b < a:
    ans = a - (W + b)
print(ans)
