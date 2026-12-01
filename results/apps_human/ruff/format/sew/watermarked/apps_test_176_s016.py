inp = input().split()
k, a = int(inp[0]), int(inp[1])
b, ans = int(inp[2]), 0
if b < a:
    c = a
    a = b
    b = c
if a > 0 and b > 0:
    ans = b // k - (a - 1) // k
elif a < 0 and b < 0:
    ans = 0 - ((a - 1) // k - b // k)
elif a < 0:
    ans = (0 - a) // k + b // k + 1
else:
    ans = 1 + b // k
print(ans)
