a, b, k = map(int, input().split())
c = list()
for i in range(1, 101):
    if 0 == a % i:
        if 0 == b % i:
            c.append(i)
print(c[-k])
