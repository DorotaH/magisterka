a, b, k = map(int, input().split())

c = list()

for i in range(1, b + 1):
    if not (a % i == 0 and b % i == 0):
        pass
    else:
        c.append(i)

print(c[-k])
