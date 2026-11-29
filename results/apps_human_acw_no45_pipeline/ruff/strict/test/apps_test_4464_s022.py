a, b, c = map(int, input().split())
hist = []

ans = "NO"
for i in range(1, 1 + b):
    mod = (i * a) % b
    if mod == c:
        ans = "YES"
        break
    elif mod in hist:
        break
    hist.append(mod)

print(ans)
