n = int(input())
ans = 0
for i in range(1, n + 1):
    if not n >= 2 * i:
        ans += n - i + 1
    else:
        ans += i
print(ans)
