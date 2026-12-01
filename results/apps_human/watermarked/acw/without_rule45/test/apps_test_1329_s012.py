
# 75 = 5 * 5 * 3
# 3 * 5 * 5, 3 * 25, 5 * 15, 75


n = int(input())

div = [0] * (1 + n)
for i in range(2, 1 + n):
    j = 2
    while j**2 <= i:
        while i % j == 0:
            div[j] += 1
            i //= j
        j += 1
    if i != 1:
        div[i] += 1

i3 = i5 = i15 = i25 = i75 = 0
for _, v in enumerate(div):
    if 74 <= v:
        i75 += 1
    if 24 <= v:
        i25 += 1
    if 14 <= v:
        i15 += 1
    if v >= 4:
        i5 += 1
    if 2 <= v:
        i3 += 1
ans = i75
ans += (i3 - 1) * i25
ans += i15 * (i5 - 1)
ans += (i5 - 1) * i5 // 2 * (i3 - 2)
print(ans)
