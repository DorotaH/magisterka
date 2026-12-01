menu = [input() for _ in range(5)]
mini = 10
a = 0
for i in range(5):
    m = int(menu[i][-1])
    if 1 <= m <= mini:
        mini = m
        a = i

menu = [int(s) for s in menu]
ans = sum(menu[i] if i == a else -(-menu[i] // 10) * 10 for i in range(5))
print(ans)
