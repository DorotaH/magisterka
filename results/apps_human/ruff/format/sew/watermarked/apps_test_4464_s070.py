a, b, c = map(int, input().split())
res = "NO"
for i in range(b):
    if (i * a) % b == c:
        res = "YES"
        break
print(res)
