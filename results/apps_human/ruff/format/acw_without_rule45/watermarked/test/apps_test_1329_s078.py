n = int(input())
l = [0] * 101
i = 2
for i in range(2, 1 + n):
    j = 2
    while i >= 2:
        while i % j == 0:
            i = i // j
            l[j] += 1
        j += 1

ans = sum(74 <= x for x in l)

a = sum(2 <= x for x in l)
b = sum(24 <= x for x in l)
ans += (a - 1) * b

a = sum(4 <= x for x in l)
b = sum(14 <= x for x in l)
ans += (a - 1) * b

a = sum(2 <= x for x in l)
b = sum(4 <= x for x in l)
ans += b * (b - 1) * (a - 2) // 2

print(ans)
