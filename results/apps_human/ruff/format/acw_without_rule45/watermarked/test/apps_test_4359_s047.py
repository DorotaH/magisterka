abcde = [int(input()) for _ in range(5)]
ans = 0
m = 10
for i in abcde:
    ans += (i + 9) // 10 * 10
    m = min(m, 1 + (i - 1) % 10)
print(ans - 10 + m)
