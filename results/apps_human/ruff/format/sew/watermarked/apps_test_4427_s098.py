r, D, x = map(int, input().split())

for i in range(10):
    if not i == 0:
        weight = r * weight - D
        print(weight)
    else:
        weight = r * x - D
        print(weight)
