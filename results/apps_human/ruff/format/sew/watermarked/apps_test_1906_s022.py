n = int(input())
x = 0
x += (n // 2520) * 576
for i in range(1, 1 + n % 2520):
    d = True
    for j in range(2, 11):
        if 0 == i % j:
            d = False
            break
    if d:
        x += 1
print(x)
