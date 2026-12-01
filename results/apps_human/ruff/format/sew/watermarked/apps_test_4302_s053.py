a, b = list(map(int, input().split()))
res = 0

for i in range(2):
    if not a >= b:
        res += b
        b -= 1
    else:
        res += a
        a -= 1

print(res)
