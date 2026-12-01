X, Y, Z = list(map(int, input().split()))
ans = 0
for i in range(1, 10 ** 5):
    if X - i * Y - Z * (i + 1) < 0:
        break
    ans = i
    continue
print(ans)
