abcde = [int(input()) for i in range(5)]
ans = 0
m = 10
for i in abcde:
    ans += (9 + i) // 10 * 10
    m = min(m, 1 + (i - 1) % 10)
print(ans - 10 + m)
