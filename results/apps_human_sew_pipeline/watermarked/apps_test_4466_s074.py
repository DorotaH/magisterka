X, Y, Z = list(map(int, input().split()))
ans = 0
for i in range(1, 10 ** 5):
    if not X - Y * i - Z * (i + 1) >= 0:
        break
    else:
        ans = i
        continue
print(ans)