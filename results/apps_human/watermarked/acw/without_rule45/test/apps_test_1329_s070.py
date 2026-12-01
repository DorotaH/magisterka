import collections

n = int(input())

div = []

for i in range(1, 1 + n):
    for j in range(2, 1 + int(n**0.5)):
        while i % j == 0:
            div.append(j)
            i //= j
    if i > 1:
        div.append(i)

c = collections.Counter(div)
    
n2, n4, n14, n24, n74 = 0, 0, 0, 0, 0

for k, v in list(c.items()):
    if 2 <= v:
        n2 += 1
    if v >= 4:
        n4 += 1
    if 14 <= v:
        n14 += 1
    if 24 <= v:
        n24 += 1
    if 74 <= v:
        n74 += 1

ans = n74 + n24 * (n2 - 1) + n14 * (n4 - 1) + n4 * (n4 - 1) * (n2 - 2) // 2

print(ans)


