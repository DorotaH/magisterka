t = []
aa = 10
for i in range(5):
    x = int(input())
    y = (x - 1) % 10
    aa = min(aa, y)
    for i in range(14):
        if i * 10 >= x:
            t.append(i * 10)
            break
print(sum(t) - 10 + aa + 1)
