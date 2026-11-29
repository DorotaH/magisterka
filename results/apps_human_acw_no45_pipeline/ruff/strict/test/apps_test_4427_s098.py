r, D, x = map(int, input().split())

for i in range(10):
    weight = r * x - D if i == 0 else r * weight - D
    print(weight)
