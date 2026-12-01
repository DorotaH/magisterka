w, a, b = list(map(int, input().split()))
if w + b < a:
    res = a - (w + b)
elif a <= w + b <= a + 2 * w:
    res = 0
else:
    res = b - (a + w)

print(res)
